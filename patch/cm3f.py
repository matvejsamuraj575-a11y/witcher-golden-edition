#!/usr/bin/env python3
# Witcher LAN mod part F: exec_args в XServerDisplayActivity + кнопки в лаунчере
import os, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
JAVA = os.path.join(SRC, 'app/src/main/java/com/winlator')
def patch(path, old, new):
    t = open(path, encoding='utf-8').read()
    assert t.count(old) == 1, 'anchor not found in ' + os.path.basename(path) + ': ' + old[:60]
    open(path, 'w', encoding='utf-8').write(t.replace(old, new, 1))
    print('patched:', os.path.basename(path))
patch(os.path.join(JAVA, 'XServerDisplayActivity.java'),
      'execPath = WineUtils.unixToDOSPath(intent.getStringExtra("exec_path"), container);',
      """execPath = WineUtils.unixToDOSPath(intent.getStringExtra("exec_path"), container);
                String intentExecArgs = intent.getStringExtra("exec_args");
                if (intentExecArgs != null && !intentExecArgs.isEmpty()) execArgs = " " + intentExecArgs;""")
patch(os.path.join(JAVA, 'WitcherLauncherActivity.java'), 'btnInstall.setOnClickListener(v -> onInstall());',
      """btnInstall.setOnClickListener(v -> onInstall());

        Button btnHost = findViewById(R.id.BtnHost);
        btnHost.setOnClickListener(v -> WitcherSetup.launchHost(this));
        Button btnJoin = findViewById(R.id.BtnJoin);
        btnJoin.setOnClickListener(v -> showJoinDialog());""")
patch(os.path.join(JAVA, 'WitcherLauncherActivity.java'), 'private void requestPermissionsIfNeeded() {',
      """private void showJoinDialog() {
        final android.content.SharedPreferences sp = WitcherSetup.prefs(this);
        String def = sp.getString("lan_addr", "");
        android.app.AlertDialog.Builder ab = new android.app.AlertDialog.Builder(this);
        ab.setTitle("Адрес сервера");
        ab.setMessage("IP хоста в сети вай-фай, порт обычно 8303. Пример: 192.168.1.5:8303");
        final android.widget.EditText input = new android.widget.EditText(this);
        input.setInputType(android.text.InputType.TYPE_CLASS_TEXT);
        input.setHint("192.168.0.5:8303");
        input.setText(def);
        ab.setView(input);
        ab.setPositiveButton("Подключиться", (d, w) -> {
            String addr = input.getText().toString().trim();
            if (!addr.isEmpty()) {
                WitcherSetup.launchJoin(this, addr);
            } else {
                Toast.makeText(this, "Введи адрес сервера", Toast.LENGTH_SHORT).show();
            }
        });
        ab.setNegativeButton("Отмена", null);
        ab.show();
    }

    private void requestPermissionsIfNeeded() {""")
print('LAN mod part F: OK')
