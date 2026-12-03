package main

import (
	"net/http"
	"net/http/httptest"
	"os"
	"os/exec"
	"strings"
	"sync/atomic"
	"testing"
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
	cmd := exec.Command("node", "browser_smoke.cjs")
	cmd.Env = append(os.Environ(), "TGWEB_TEST_URL="+server.URL)
	if out, err := cmd.CombinedOutput(); err != nil {
		t.Fatalf("%v: %s", err, out)
	} else {
		if gatewayRequests.Load() == 0 {
			t.Fatal("Browser bypassed gateway")
		}
		t.Log(string(out))
	}
}
