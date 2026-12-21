#!/usr/bin/env python3
# Witcher LAN mod: долгий тап по статусу показывает IP телефона
import os, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
JAVA = os.path.join(SRC, 'app/src/main/java/com/winlator')
WLA = os.path.join(JAVA, 'WitcherLauncherActivity.java')
def patch(path, old, new):
    t = open(path, encoding='utf-8').read()
    assert t.count(old) == 1, 'anchor not found in ' + os.path.basename(path) + ': ' + old[:50]
    open(path, 'w', encoding='utf-8').write(t.replace(old, new, 1))
    print('patched:', os.path.basename(path))
patch(WLA, 'statusText = findViewById(R.id.StatusText);', """statusText = findViewById(R.id.StatusText);
        statusText.setOnLongClickListener(v -> {
            try {
                java.util.ArrayList<String> ips = new java.util.ArrayList<>();
                java.util.Enumeration<java.net.NetworkInterface> nis = java.net.NetworkInterface.getNetworkInterfaces();
                while (nis.hasMoreElements()) {
                    java.net.NetworkInterface ni = nis.nextElement();
                    if (ni.isUp() && !ni.isLoopback()) {
                        java.util.Enumeration<java.net.InetAddress> addrs = ni.getInetAddresses();
                        while (addrs.hasMoreElements()) {
                            java.net.InetAddress a = addrs.nextElement();
                            if (a instanceof java.net.Inet4Address) ips.add(ni.getName() + ": " + a.getHostAddress());
                        }
                    }
                }
                if (ips.isEmpty()) {
                    Toast.makeText(this, "Wi-Fi не подключён", Toast.LENGTH_LONG).show();
                } else {
                    Toast.makeText(this, "IP телефона: " + android.text.TextUtils.join("  ", ips), Toast.LENGTH_LONG).show();
                }
            } catch (Exception e) {
                Toast.makeText(this, "IP не найден: " + e.getMessage(), Toast.LENGTH_SHORT).show();
            }
            return true;
        });""")
print('LAN mod: OK')
