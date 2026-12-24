package app.anttreader;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.webkit.JavascriptInterface;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import org.json.JSONObject;
import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;

public final class MainActivity extends Activity {
    private WebView web;
    private String pendingExport;
    private static final String ORIGIN = "https://reader.antt.local";
    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        web = new WebView(this);
        web.setBackgroundColor(0xfff7f5f0);
        web.getSettings().setJavaScriptEnabled(true);
        web.getSettings().setDomStorageEnabled(true);
        web.getSettings().setAllowFileAccess(false);
        web.getSettings().setAllowContentAccess(false);
        web.getSettings().setBuiltInZoomControls(false);
        web.getSettings().setMediaPlaybackRequiresUserGesture(true);
        web.addJavascriptInterface(new Bridge(), "ReaderAndroid");
        // Debugging can be enabled explicitly through adb for the development build only.
        WebView.setWebContentsDebuggingEnabled(getIntent().getBooleanExtra("debugWebView", false));
        web.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                return !request.getUrl().toString().startsWith(ORIGIN + "/");
            }
            @Override public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                Uri uri = request.getUrl();
                if (!"https".equals(uri.getScheme()) || !"reader.antt.local".equals(uri.getHost())) return blocked();
                String path = uri.getPath();
                if (path == null || path.contains("..")) return blocked();
                if (path.equals("/")) path = "/index.html";
                try {
                    String mime = path.endsWith(".js") ? "text/javascript" : path.endsWith(".css") ? "text/css" : path.endsWith(".json") ? "application/json" : path.endsWith(".svg") ? "image/svg+xml" : path.endsWith(".ttf") ? "font/ttf" : "text/html";
                    return new WebResourceResponse(mime, "UTF-8", getAssets().open("web" + path));
                } catch (Exception e) { return blocked(); }
            }
        });
        setContentView(web);
        web.loadUrl(ORIGIN + "/index.html");
    }
    private WebResourceResponse blocked() {
        return new WebResourceResponse("text/plain", "UTF-8", 404, "Not found", java.util.Collections.emptyMap(), new ByteArrayInputStream(new byte[0]));
    }
    private void report(String messageKey) {
        web.evaluateJavascript("window.nativeNotice && window.nativeNotice(" + JSONObject.quote(messageKey) + ")", null);
    }
    public final class Bridge {
        @JavascriptInterface public void closeApp() { runOnUiThread(() -> finish()); }
        @JavascriptInterface public void copy(String text) {
            runOnUiThread(() -> ((ClipboardManager)getSystemService(CLIPBOARD_SERVICE)).setPrimaryClip(ClipData.newPlainText("AnTT", text)));
        }
        @JavascriptInterface public void exportProgress(String json) {
            if (json.length() > 1000000) return;
            runOnUiThread(() -> {
                pendingExport = json;
                Intent intent = new Intent(Intent.ACTION_CREATE_DOCUMENT).setType("application/json").addCategory(Intent.CATEGORY_OPENABLE).putExtra(Intent.EXTRA_TITLE, "antt-reader-progress.json");
                try { startActivityForResult(intent, 101); }
                catch (Exception e) { report("filePickerUnavailable"); }
            });
        }
        @JavascriptInterface public void importProgress() {
            runOnUiThread(() -> {
                Intent intent = new Intent(Intent.ACTION_OPEN_DOCUMENT).setType("*/*").addCategory(Intent.CATEGORY_OPENABLE);
                try { startActivityForResult(intent, 102); }
                catch (Exception e) { report("filePickerUnavailable"); }
            });
        }
    }
    @Override protected void onActivityResult(int request, int result, Intent data) {
        super.onActivityResult(request, result, data);
        if (result != RESULT_OK || data == null || data.getData() == null) { pendingExport = null; return; }
        try {
            if (request == 101 && pendingExport != null) {
                try (OutputStream out = getContentResolver().openOutputStream(data.getData())) { out.write(pendingExport.getBytes(StandardCharsets.UTF_8)); }
                pendingExport = null;
                report("exported");
            } else if (request == 102) {
                ByteArrayOutputStream bytes = new ByteArrayOutputStream();
                try (InputStream in = getContentResolver().openInputStream(data.getData())) {
                    byte[] buffer = new byte[8192]; int n;
                    while ((n = in.read(buffer)) > 0) { bytes.write(buffer, 0, n); if (bytes.size() > 1000000) throw new Exception("File too large"); }
                }
                String json = bytes.toString("UTF-8");
                web.evaluateJavascript("window.importProgressText(" + JSONObject.quote(json) + ")", null);
            }
        } catch (Exception e) { report("fileReadWriteError"); }
    }
    @Override public void onBackPressed() { web.evaluateJavascript("window.readerBack()", null); }
    @Override protected void onPause() { super.onPause(); web.onPause(); }
    @Override protected void onResume() { super.onResume(); web.onResume(); }
    @Override protected void onDestroy() { web.removeJavascriptInterface("ReaderAndroid"); web.destroy(); super.onDestroy(); }
}
