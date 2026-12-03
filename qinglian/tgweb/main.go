// Fixed Telegram MTProto gateway. Does not decode or retain MTProto frames.
package main

import (
	"crypto/tls"
	"flag"
	"io"
	"log"
	"net"
	"net/http"
	"net/http/httputil"
	"net/url"
	"os"
	"path"
	"regexp"
	"strings"
	"time"
)

const prefix = "/tgweb/"

var wsHost = regexp.MustCompile(`^kws[1-5](-1)?\.web\.telegram\.org$`)
var httpHost = regexp.MustCompile(`^(pluto|venus|aurora|vesta|flora)(-1)?\.web\.telegram\.org$`)

func telegramTarget(p string) (*url.URL, bool) {
	parts := strings.Split(p, "/")
	if len(parts) != 2 {
		return nil, false
	}
	host, endpoint := parts[0], parts[1]
	isWS := wsHost.MatchString(host)
	if isWS && (endpoint == "apiws" || endpoint == "apiws_premium") || httpHost.MatchString(host) && endpoint == "apiw1" {
		return &url.URL{Scheme: "https", Host: host, Path: "/" + endpoint}, isWS
	}
	return nil, false
}

func handler(root string) http.Handler {
	transport := &http.Transport{Proxy: http.ProxyFromEnvironment, DialContext: (&net.Dialer{Timeout: 10 * time.Second, KeepAlive: 30 * time.Second}).DialContext, TLSClientConfig: &tls.Config{MinVersion: tls.VersionTLS12}, TLSHandshakeTimeout: 10 * time.Second, ResponseHeaderTimeout: 35 * time.Second, IdleConnTimeout: 90 * time.Second, MaxIdleConns: 80, MaxIdleConnsPerHost: 8}
	files := http.FileServer(http.Dir(root))
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("X-Content-Type-Options", "nosniff")
		w.Header().Set("Referrer-Policy", "same-origin")
		if r.URL.Path == "/tgweb" {
			http.Redirect(w, r, prefix, http.StatusPermanentRedirect)
			return
		}
		if !strings.HasPrefix(r.URL.Path, prefix) {
			http.NotFound(w, r)
			return
		}
		if r.URL.Path == prefix+"healthz" {
			w.Header().Set("Cache-Control", "no-store")
			io.WriteString(w, "tgweb-ok\n")
			return
		}
		if strings.HasPrefix(r.URL.Path, prefix+"_mt/") {
			if r.URL.RawQuery != "" || r.URL.RawPath != "" {
				http.Error(w, "Invalid endpoint", 400)
				return
			}
			target, isWS := telegramTarget(strings.TrimPrefix(r.URL.Path, prefix+"_mt/"))
			if target == nil {
				http.NotFound(w, r)
				return
			}
			// Browser-origin boundary also covers WebSocket handshakes (no CORS there).
			if r.Header.Get("Origin") != "https://"+r.Host {
				http.Error(w, "Origin required", 403)
				return
			}
			if isWS {
				if r.Method != "GET" || !strings.EqualFold(r.Header.Get("Upgrade"), "websocket") {
					http.Error(w, "WebSocket required", 400)
					return
				}
			} else if r.Method != "POST" {
				http.Error(w, "POST required", 405)
				return
			}
			proxy := &httputil.ReverseProxy{Transport: transport, ErrorLog: log.New(io.Discard, "", 0), Rewrite: func(pr *httputil.ProxyRequest) {
				pr.Out.URL.Scheme = "https"
				pr.Out.URL.Host = target.Host
				pr.Out.URL.Path = target.Path
				pr.Out.URL.RawPath = ""
				pr.Out.URL.RawQuery = ""
				pr.Out.Host = target.Host
				for _, h := range []string{"Cookie", "Authorization", "Referer", "Forwarded", "X-Forwarded-For", "X-Forwarded-Host", "X-Forwarded-Proto", "CF-Connecting-IP"} {
					pr.Out.Header.Del(h)
				}
				pr.Out.Header.Set("Origin", "https://web.telegram.org")
				pr.Out.Header.Set("User-Agent", "Telegram-Web-Gateway/1.0")
			}, ModifyResponse: func(res *http.Response) error {
				res.Header.Del("Set-Cookie")
				res.Header.Del("Access-Control-Allow-Origin")
				res.Header.Set("Cache-Control", "no-store")
				return nil
			}, ErrorHandler: func(w http.ResponseWriter, r *http.Request, err error) {
				http.Error(w, "Telegram upstream unavailable", 502)
			}}
			if !isWS {
				r.Body = http.MaxBytesReader(w, r.Body, 32<<20)
			}
			proxy.ServeHTTP(w, r)
			return
		}
		if r.Method != "GET" && r.Method != "HEAD" {
			http.Error(w, "Method not allowed", 405)
			return
		}
		rel := strings.TrimPrefix(r.URL.Path, prefix)
		if strings.Contains(rel, "\\") || strings.Contains(rel, "..") {
			http.NotFound(w, r)
			return
		}
		for _, segment := range strings.Split(rel, "/") {
			if strings.HasPrefix(segment, ".") {
				http.NotFound(w, r)
				return
			}
		}
		// No directory listings and no index.html fallback for missing worker/assets.
		local := path.Join(root, rel)
		info, err := os.Stat(local)
		if err != nil || info.IsDir() && rel != "" {
			http.NotFound(w, r)
			return
		}
		w.Header().Set("Service-Worker-Allowed", prefix)
		w.Header().Set("Cache-Control", "no-cache")
		clone := r.Clone(r.Context())
		u := *r.URL
		clone.URL = &u
		clone.URL.Path = "/" + rel
		files.ServeHTTP(w, clone)
	})
}

func main() {
	root := flag.String("root", "/opt/tgweb/current/web", "static assets")
	flag.Parse()
	s := &http.Server{Addr: "127.0.0.1:9187", Handler: handler(*root), ReadHeaderTimeout: 10 * time.Second, IdleTimeout: 90 * time.Second, MaxHeaderBytes: 32 << 10, ErrorLog: log.New(io.Discard, "", 0)}
	log.Fatal(s.ListenAndServe())
}
