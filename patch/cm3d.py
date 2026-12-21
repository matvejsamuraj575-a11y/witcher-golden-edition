#!/usr/bin/env python3
# Witcher LAN mod part 2: кнопки LAN (создать сервер / подключиться) + exec_args
import os, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
JAVA = os.path.join(SRC, 'app/src/main/java/com/winlator')
XSDA = os.path.join(JAVA, 'XServerDisplayActivity.java')
WLA = os.path.join(JAVA, 'WitcherLauncherActivity.java')
SETUP = os.path.join(JAVA, 'WitcherSetup.java')
XML = os.path.join(SRC, 'app/src/main/res/layout/activity_witcher_launcher.xml')
def patch(path, old, new):
    t = open(path, encoding='utf-8').read()
    assert t.count(old) == 1, 'anchor not found in ' + os.path.basename(path) + ': ' + old[:60]
    open(path, 'w', encoding='utf-8').write(t.replace(old, new, 1))
    print('patched:', os.path.basename(path))
NL = chr(10)
CONTROLLER_BTN = '<Button' + NL + '            android:id="@+id/BtnController"' + NL + '            android:layout_width="260dp"' + NL + '            android:layout_height="wrap_content"' + NL + '            android:text="Геймпад: подключить"' + NL + '            android:textColor="#d9a63f"' + NL + '            android:textSize="13sp"' + NL + '            android:layout_marginTop="8dp"' + NL + '            android:background="@drawable/btn_dark" />'
LAN_BTNS = CONTROLLER_BTN + NL + NL + '        <Button' + NL + '            android:id="@+id/BtnLanHost"' + NL + '            android:layout_width="260dp"' + NL + '            android:layout_height="wrap_content"' + NL + '            android:text="LAN: создать сервер"' + NL + '            android:textColor="#d9a63f"' + NL + '            android:textSize="13sp"' + NL + '            android:layout_marginTop="8dp"' + NL + '            android:background="@drawable/btn_gold" />' + NL + NL + '        <Button' + NL + '            android:id="@+id/BtnLanJoin"' + NL + '            android:layout_width="260dp"' + NL + '            android:layout_height="wrap_content"' + NL + '            android:text="LAN: подключиться"' + NL + '            android:textColor="#d9a63f"' + NL + '            android:textSize="13sp"' + NL + '            android:layout_marginTop="8dp"' + NL + '            android:background="@drawable/btn_dark" />'
patch(XML, CONTROLLER_BTN, LAN_BTNS)
XSDA_EXTRA = '        if (getIntent().hasExtra("exec_args")) {' + NL + '            String execArgsExtra = getIntent().getStringExtra("exec_args");' + NL + '            if (execArgsExtra != null && !execArgsExtra.isEmpty()) getOverrideEnvVars().put("EXTRA_EXEC_ARGS", execArgsExtra);' + NL + '        }' + NL + '        preloaderDialog.show(R.string.starting_up);'
patch(XSDA, '        preloaderDialog.show(R.string.starting_up);', XSDA_EXTRA)
patch(WLA, '        btnController.setOnClickListener(v -> WitcherSetup.controllerSetup(this));',
      '        btnController.setOnClickListener(v -> WitcherSetup.controllerSetup(this));' + NL + '        Button btnLanHost = findViewById(R.id.BtnLanHost);' + NL + '        Button btnLanJoin = findViewById(R.id.BtnLanJoin);' + NL + '        btnLanHost.setOnClickListener(v -> WitcherSetup.lanHost(this));' + NL + '        btnLanJoin.setOnClickListener(v -> WitcherSetup.lanJoin(this));')
SETUP_METHODS = """
    public static void lanHost(Context context) {
        java.util.ArrayList<String> all = findExeFiles();
        java.util.ArrayList<String> srv = new java.util.ArrayList<>();
        for (String p : all) {
            String n = p.toLowerCase();
            if (n.contains("srv") || n.contains("server")) srv.add(p);
        }
        if (srv.isEmpty()) {
            Toast.makeText(context, "Серверный exe не найден. Положи Teeworlds в папку игры", Toast.LENGTH_LONG).show();
            return;
        }
        if (srv.size() == 1) launchExePath(context, srv.get(0), null);
        else pickFrom(context, "Сервер: выбери exe", srv, p -> launchExePath(context, p, null));
    }
    public static void lanJoin(Context context) {
        SharedPreferences p = prefs(context);
        android.widget.EditText input = new android.widget.EditText(context);
        input.setHint("192.168.1.5");
        input.setTextColor(0xFFFFFFFF);
        input.setHintTextColor(0xFF808080);
        input.setText(p.getString("lan_join_ip", ""));
        int pad = (int)(12 * context.getResources().getDisplayMetrics().density);
        android.widget.LinearLayout wrap = new android.widget.LinearLayout(context);
        wrap.setOrientation(android.widget.LinearLayout.VERTICAL);
        wrap.setPadding(pad, pad, pad, pad);
        wrap.addView(input);
        new androidx.appcompat.app.AlertDialog.Builder(context)
                .setTitle("IP хоста по Wi-Fi")
                .setMessage("IP другого телефона: долгий тап по статусу в лаунчере")
                .setView(wrap)
                .setPositiveButton("Подключиться", (d, w) -> {
                    String ip = input.getText().toString().trim();
                    if (ip.isEmpty()) {
                        Toast.makeText(context, "IP не указан", Toast.LENGTH_SHORT).show();
                        return;
                    }
                    if (!ip.contains(":")) ip = ip + ":8303";
                    p.edit().putString("lan_join_ip", ip).apply();
                    java.util.ArrayList<String> all = findExeFiles();
                    java.util.ArrayList<String> clients = new java.util.ArrayList<>();
                    for (String e : all) {
                        String n = e.toLowerCase();
                        if (n.contains("srv") || n.contains("server")) continue;
                        if (n.contains("teeworlds")) clients.add(e);
                    }
                    if (clients.isEmpty()) for (String e : all) clients.add(e);
                    if (clients.isEmpty()) {
                        Toast.makeText(context, "exe не найден: положи Teeworlds в папку игры", Toast.LENGTH_LONG).show();
                        return;
                    }
                    String args = "connect " + ip;
                    if (clients.size() == 1) launchExePath(context, clients.get(0), args);
                    else pickFrom(context, "Клиент: выбери exe", clients, c2 -> launchExePath(context, c2, args));
                })
                .setNegativeButton("Отмена", null)
                .show();
    }
    private static void launchExePath(Context context, String path, String args) {
        try {
            ContainerManager cm = new ContainerManager(context);
            Container c = findWitcher(cm);
            if (c == null) {
                Toast.makeText(context, "Контейнер игры ещё не создан — нажми ИГРАТЬ", Toast.LENGTH_LONG).show();
                return;
            }
            applySettings(context, c);
            Intent intent = new Intent(context, XServerDisplayActivity.class);
            intent.putExtra("container_id", c.id);
            intent.putExtra("exec_path", path);
            if (args != null && !args.isEmpty()) intent.putExtra("exec_args", args);
            intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
            context.startActivity(intent);
        } catch (Exception e) {
            Toast.makeText(context, "Не удалось запустить: " + e.getMessage(), Toast.LENGTH_LONG).show();
        }
    }
    private static void pickFrom(Context context, String title, java.util.ArrayList<String> items, java.util.function.Consumer<String> action) {
        String[] names = new String[items.size()];
        for (int i = 0; i < items.size(); i++) {
            String p = items.get(i);
            names[i] = p.substring(p.lastIndexOf('/') + 1);
        }
        new androidx.appcompat.app.AlertDialog.Builder(context)
                .setTitle(title)
                .setItems(names, (d, w) -> action.accept(items.get(w)))
                .setNegativeButton("Отмена", null)
                .show();
    }
"""
METHOD = chr(10).join(l for l in SETUP_METHODS.split(chr(10)) if l.strip() != '')
t = open(SETUP, encoding='utf-8').read().rstrip()
assert t.endswith('}'), 'SETUP does not end with }'
open(SETUP, 'w', encoding='utf-8').write(t[:-1] + METHOD + NL + '}')
print('patched:', os.path.basename(SETUP))
print('LAN mod part 2: OK')
