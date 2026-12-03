package main

import (
	"context"
	"crypto/sha256"
	"encoding/base64"
	"net/http"
	"net/http/httptest"
	"os"
	"os/exec"
	"strings"
	"sync/atomic"
	"testing"
	"time"
)

func TestUnauthenticatedBrowser(t *testing.T) {
	root := os.Getenv("TGWEB_WEB")
	if root == "" {
		t.Skip("integration build assets not supplied")
	}
	var gatewayRequests atomic.Int64
	inner := handler(root)
	server := httptest.NewTLSServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if strings.HasPrefix(r.URL.Path, prefix+"_mt/") {
			gatewayRequests.Add(1)
		}
		inner.ServeHTTP(w, r)
	}))
	defer server.Close()
	ctx, cancel := context.WithTimeout(context.Background(), 150*time.Second)
	defer cancel()
	cmd := exec.CommandContext(ctx, "node", "browser_smoke.cjs")
	spki := sha256.Sum256(server.Certificate().RawSubjectPublicKeyInfo)
	cmd.Env = append(os.Environ(), "TGWEB_TEST_URL="+server.URL, "TGWEB_TEST_SPKI="+base64.StdEncoding.EncodeToString(spki[:]))
	if out, err := cmd.CombinedOutput(); err != nil {
		t.Fatalf("%v: %s", err, out)
	} else {
		if gatewayRequests.Load() == 0 {
			t.Fatal("Browser bypassed gateway")
		}
		t.Log(string(out))
	}
}
