package main

import (
	"net/http/httptest"
	"os"
	"os/exec"
	"testing"
)

func TestUnauthenticatedBrowser(t *testing.T) {
	root := os.Getenv("TGWEB_WEB")
	if root == "" {
		t.Skip("integration build assets not supplied")
	}
	server := httptest.NewTLSServer(handler(root))
	defer server.Close()
	cmd := exec.Command("node", "browser_smoke.cjs")
	cmd.Env = append(os.Environ(), "TGWEB_TEST_URL="+server.URL)
	if out, err := cmd.CombinedOutput(); err != nil {
		t.Fatalf("%v: %s", err, out)
	} else {
		t.Log(string(out))
	}
}
