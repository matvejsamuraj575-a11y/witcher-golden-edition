#!/usr/bin/env python3
# Witcher Exe Picker: выбор запускаемого exe + переименование в Witcher Gold Edition.
import os, sys

SRC = sys.argv[1] if len(sys.argv) > 1 else "app-src"
JAVA = os.path.join(SRC, "app/src/main/java/com/winlator")
SETUP = os.path.join(JAVA, "WitcherSetup.java")WLA = os.path.join(JAVA, "WitcherLauncherActivity.java")
STR = os.path.join(SRC, "app/src/main/res/values/strings.xml")

def patch(path, old, new):
    t = open(path, encoding="utf-8").read()
    assert t.count(old) == 1, "anchor not found in " + os.path.basename(path) + ": " + old[:50]
    open(path, "w", encoding="utf-8").write(t.replace(old, new, 1))
    print("patched:", os.path.basename(path))METHOD = """
    public static final String KEY_EXE = "game_exe";

    public static String exePath(Context context) {
        SharedPreferences p = prefs(context);
        String e = p.getString(KEY_EXE, null);
        if (e != null && new File(e).isFile()) return e;
        if (new File(EXE_PATH).isFile()) return EXE_PATH;
        java.util.ArrayList<String> found = findExeFiles();
        if (found.size() > 0) {
            p.edit().putString(KEY_EXE, found.get(0)).apply();
            return found.get(0);
        }
        return EXE_PATH;
    }public static java.util.ArrayList<String> findExeFiles() {
        java.util.ArrayList<String> out = new java.util.ArrayList<>();
        java.io.File root = new File(GAME_DIR);
        java.util.Stack<java.io.File> stack = new java.util.Stack<>();
        if (root.isDirectory()) stack.push(root);
        while (!stack.isEmpty()) {
            java.io.File d = stack.pop();
            java.io.File[] list = d.listFiles();
            if (list == null) continue;
            for (java.io.File f : list) {
                if (f.isDirectory()) stack.push(f);
                else if (f.getName().toLowerCase().endsWith(".exe")) out.add(f.getAbsolutePath());
            }
        }
        java.util.Collections.sort(out);
        return out;
    }public static void pickExe(Context context) {
        java.util.ArrayList<String> files = findExeFiles();
        if (files.isEmpty()) {
            Toast.makeText(context, "В Download/Games/Witcher нет .exe файлов", Toast.LENGTH_LONG).show();
            return;
        }
        String[] names = files.toArray(new String[0]);
        for (int i = 0; i < names.length; i++) names[i] = names[i].substring(GAME_DIR.length() + 1);
        new androidx.appcompat.app.AlertDialog.Builder(context)
                .setTitle("Выбери exe для запуска")
                .setItems(names, (d, w) -> {
                    prefs(context).edit().putString(KEY_EXE, files.get(w)).apply();
                    Toast.makeText(context, "Выбран: " + names[w], Toast.LENGTH_SHORT).show();
                })
                .show();
    }
"""patch(SETUP, "        return new File(EXE_PATH).isFile();",
      "        return new File(EXE_PATH).isFile() || findExeFiles().size() > 0;")
patch(SETUP, "            intent.putExtra(\\"exec_path\\", EXE_PATH);",
      "            intent.putExtra(\\"exec_path\\", exePath(context));")
patch(SETUP, "        c.addControllerBinding(ecb);\\n    }\\n}",
      "        c.addControllerBinding(ecb);\\n    }\\n" + METHOD + "}")

patch(WLA, "        WitcherSetup.launchGame(this);",
      """        if (WitcherSetup.prefs(this).getString(WitcherSetup.KEY_EXE, null) == null) {
            WitcherSetup.pickExe(this);
            return;
        }
        WitcherSetup.launchGame(this);""")

patch(WLA, "        btnPlay.setOnClickListener(v -> onPlay());",
      """        btnPlay.setOnClickListener(v -> onPlay());
        btnPlay.setOnLongClickListener(v -> {
            WitcherSetup.pickExe(this);
            return true;
        });""")

patch(WLA, '            statusText.setText("Файлы игры найдены — можно играть");',
      """            String exeName = WitcherSetup.exePath(this);
            exeName = exeName.substring(WitcherSetup.GAME_DIR.length() + 1);
            if (exeName.length() > 40) exeName = "..." + exeName.substring(exeName.length() - 37);
            statusText.setText("Готово: " + exeName);""")

patch(STR, "Witcher Launcher", "Witcher Gold Edition")

print("Exe Picker: OK")
