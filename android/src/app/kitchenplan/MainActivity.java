package app.kitchenplan;

import android.app.Activity;
import android.content.ContentResolver;
import android.content.ContentUris;
import android.content.ContentValues;
import android.content.Intent;
import android.database.Cursor;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.provider.MediaStore;
import android.view.View;
import android.view.Window;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;

/** Thin native shell: shows the offline web app from assets, keeps the screen on while cooking,
 *  routes the Android back button into the app, and lets the app save / open backup files. */
public class MainActivity extends Activity {
    private static final int REQ_SAVE = 1, REQ_OPEN = 2;
    private static final String FOLDER = "KitchenPlan";
    private WebView web;
    private String pendingText;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        Window w = getWindow();
        w.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        int bg = Color.parseColor("#F2F4F3");
        w.setStatusBarColor(bg);
        w.setNavigationBarColor(Color.WHITE);
        int ui = View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR;
        if (Build.VERSION.SDK_INT >= 26) ui |= View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR;
        w.getDecorView().setSystemUiVisibility(ui);

        web = new WebView(this);
        web.setBackgroundColor(bg);
        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setTextZoom(100);
        s.setSupportZoom(false);
        web.addJavascriptInterface(new Bridge(), "Android");
        web.setWebChromeClient(new WebChromeClient());
        web.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView view, String url) {
                if (url.startsWith("file:///android_asset/")) return false;
                try { startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url))); } catch (Exception ignored) { }
                return true;
            }
        });
        if (state == null || web.restoreState(state) == null) {
            web.loadUrl("file:///android_asset/index.html");
        }
        setContentView(web);
    }

    /** Methods the web app can call as window.Android.* */
    class Bridge {
        /** Silent backup: writes (or overwrites) Downloads/KitchenPlan/<name>. Returns where it went, "" on failure. */
        @JavascriptInterface
        public String autoSave(String name, String mime, String text) {
            return writeToDownloads(name, mime, text);
        }

        /** Lets the user choose where to save (Downloads, Google Drive, ...). Result: window.appSaved(true|false). */
        @JavascriptInterface
        public void saveAs(final String name, final String mime, final String text) {
            runOnUiThread(new Runnable() {
                @Override
                public void run() {
                    pendingText = text;
                    Intent i = new Intent(Intent.ACTION_CREATE_DOCUMENT);
                    i.addCategory(Intent.CATEGORY_OPENABLE);
                    i.setType(mime);
                    i.putExtra(Intent.EXTRA_TITLE, name);
                    try { startActivityForResult(i, REQ_SAVE); } catch (Exception e) { callJs("window.appSaved && window.appSaved(false)"); }
                }
            });
        }

        /** Lets the user pick a backup file. Result: window.appImport("<file text>"). */
        @JavascriptInterface
        public void openBackup() {
            runOnUiThread(new Runnable() {
                @Override
                public void run() {
                    Intent i = new Intent(Intent.ACTION_OPEN_DOCUMENT);
                    i.addCategory(Intent.CATEGORY_OPENABLE);
                    i.setType("*/*");
                    try { startActivityForResult(i, REQ_OPEN); } catch (Exception ignored) { }
                }
            });
        }
    }

    private String writeToDownloads(String name, String mime, String text) {
        try {
            byte[] bytes = text.getBytes(StandardCharsets.UTF_8);
            if (Build.VERSION.SDK_INT >= 29) {
                ContentResolver cr = getContentResolver();
                Uri coll = MediaStore.Downloads.EXTERNAL_CONTENT_URI;
                String rel = Environment.DIRECTORY_DOWNLOADS + "/" + FOLDER + "/";
                Uri uri = null;
                Cursor c = cr.query(coll, new String[]{MediaStore.MediaColumns._ID},
                        MediaStore.MediaColumns.DISPLAY_NAME + "=? AND " + MediaStore.MediaColumns.RELATIVE_PATH + "=?",
                        new String[]{name, rel}, null);
                if (c != null) {
                    if (c.moveToFirst()) uri = ContentUris.withAppendedId(coll, c.getLong(0));
                    c.close();
                }
                if (uri == null) {
                    ContentValues v = new ContentValues();
                    v.put(MediaStore.MediaColumns.DISPLAY_NAME, name);
                    v.put(MediaStore.MediaColumns.MIME_TYPE, mime);
                    v.put(MediaStore.MediaColumns.RELATIVE_PATH, rel);
                    uri = cr.insert(coll, v);
                }
                if (uri == null) return "";
                OutputStream os = cr.openOutputStream(uri, "wt");
                if (os == null) return "";
                os.write(bytes);
                os.close();
                return "Download/" + FOLDER + "/" + name;
            } else {
                File dir = new File(getExternalFilesDir(null), FOLDER);
                if (!dir.exists() && !dir.mkdirs()) return "";
                File f = new File(dir, name);
                FileOutputStream os = new FileOutputStream(f);
                os.write(bytes);
                os.close();
                return f.getAbsolutePath();
            }
        } catch (Exception e) {
            return "";
        }
    }

    @Override
    protected void onActivityResult(int req, int res, Intent data) {
        super.onActivityResult(req, res, data);
        Uri uri = (res == RESULT_OK && data != null) ? data.getData() : null;
        if (req == REQ_SAVE) {
            boolean ok = false;
            if (uri != null && pendingText != null) {
                try {
                    OutputStream os = getContentResolver().openOutputStream(uri, "wt");
                    if (os != null) { os.write(pendingText.getBytes(StandardCharsets.UTF_8)); os.close(); ok = true; }
                } catch (Exception ignored) { }
            }
            pendingText = null;
            if (uri != null) callJs("window.appSaved && window.appSaved(" + ok + ")");
        } else if (req == REQ_OPEN && uri != null) {
            try {
                InputStream in = getContentResolver().openInputStream(uri);
                if (in == null) return;
                ByteArrayOutputStream buf = new ByteArrayOutputStream();
                byte[] b = new byte[16384];
                int n, total = 0;
                while ((n = in.read(b)) > 0 && total < 20 * 1024 * 1024) { buf.write(b, 0, n); total += n; }
                in.close();
                String text = new String(buf.toByteArray(), StandardCharsets.UTF_8);
                callJs("window.appImport && window.appImport(" + JSONObject.quote(text) + ")");
            } catch (Exception e) {
                callJs("window.appImport && window.appImport('')");
            }
        }
    }

    private void callJs(String js) {
        web.evaluateJavascript(js, null);
    }

    @Override
    protected void onSaveInstanceState(Bundle out) {
        super.onSaveInstanceState(out);
        web.saveState(out);
    }

    @Override
    public void onBackPressed() {
        web.evaluateJavascript("(window.appBack && window.appBack()) ? 1 : 0", new ValueCallback<String>() {
            @Override
            public void onReceiveValue(String handled) {
                if (!"1".equals(handled)) finish();
            }
        });
    }
}
