package main

import (
	"net/http/httptest"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func TestFixedTargets(t *testing.T) {
	for _, p := range []string{"kws1.web.telegram.org/apiws", "kws5-1.web.telegram.org/apiws_premium", "flora-1.web.telegram.org/apiw1"} {
		if u, _ := telegramTarget(p); u == nil {
			t.Fatal(p)
		}
	}
	for _, p := range []string{"evil.com/apiws", "kws1.web.telegram.org.evil.com/apiws", "kws6.web.telegram.org/apiws", "kws1.web.telegram.org/apiw1", "flora.web.telegram.org/apiws", "127.0.0.1/apiws", "kws1.web.telegram.org/apiws/extra", "kws1.web.telegram.org/../apiws"} {
		if u, _ := telegramTarget(p); u != nil {
			t.Fatal(p)
		}
	}
}
func TestStaticAndOriginBoundaries(t *testing.T) {
	root := t.TempDir()
	os.WriteFile(filepath.Join(root, "index.html"), []byte("static login"), 0600)
	os.Mkdir(filepath.Join(root, "assets"), 0700)
	os.WriteFile(filepath.Join(root, ".secret"), []byte("private"), 0600)
	h := handler(root)
	for _, tc := range []struct {
		method, path, origin string
		status               int
	}{
		{"GET", "/tgweb", "", 308}, {"GET", "/tgweb/", "", 200}, {"GET", "/tgweb/healthz", "", 200}, {"GET", "/tgweb/assets/", "", 404}, {"GET", "/tgweb/.secret", "", 404}, {"GET", "/tgweb/missing.js", "", 404}, {"GET", "/tgweb/../.secret", "", 404}, {"GET", "/music/", "", 404},
		{"GET", "/tgweb/_mt/kws1.web.telegram.org/apiws", "https://attacker.example", 403}, {"GET", "/tgweb/_mt/kws1.web.telegram.org/apiws", "https://gaozy.tech", 400}, {"GET", "/tgweb/_mt/evil.com/apiws", "https://gaozy.tech", 404}, {"POST", "/tgweb/_mt/flora.web.telegram.org/apiw1?target=localhost", "https://gaozy.tech", 400}, {"GET", "/tgweb/_mt/flora.web.telegram.org/apiw1", "https://gaozy.tech", 405},
	} {
		r := httptest.NewRequest(tc.method, "https://gaozy.tech"+tc.path, strings.NewReader(""))
		r.Header.Set("Origin", tc.origin)
		w := httptest.NewRecorder()
		h.ServeHTTP(w, r)
		if w.Code != tc.status {
			t.Errorf("%s: got %d want %d", tc.path, w.Code, tc.status)
		}
	}
}
