#!/usr/bin/env python3
# Witcher LAN mod part D: сервер и подключение в WitcherSetup
import os, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
SETUP = os.path.join(SRC, 'app/src/main/java/com/winlator/WitcherSetup.java')
def patch(path, old, new):
    t = open(path, encoding='utf-8').read()
    assert t.count(old) == 1, 'anchor not found: ' + old[:60]
    open(path, 'w', encoding='utf-8').write(t.replace(old, new, 1))
    print('patched:', os.path.basename(path))
OLD = r'''    public static void launchGame(Context context) {
        try {
            ContainerManager cm = new ContainerManager(context);
            Container c = findWitcher(cm);
            if (c == null) {
                createContainerIfNeeded(context, cm, () -> launchGame(context));
                Toast.makeText(context, "Создаю контейнер игры...", Toast.LENGTH_SHORT).show();
                return;
            }
            applySettings(context, c);
            Intent intent = new Intent(context, XServerDisplayActivity.class);
            intent.putExtra("container_id", c.id);
            intent.putExtra("exec_path", exePath(context));
            intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
            context.startActivity(intent);
        } catch (Exception e) {
            Toast.makeText(context, "Не удалось запустить: " + e.getMessage(), Toast.LENGTH_LONG).show();
        }
    }'''
NEW = r'''    public static void launchGame(Context context) {
        launchGame(context, exePath(context), null);
    }

    public static void launchGame(Context context, String exePath, String args) {
        try {
            ContainerManager cm = new ContainerManager(context);
            Container c = findWitcher(cm);
            if (c == null) {
                createContainerIfNeeded(context, cm, () -> launchGame(context, exePath, args));
                Toast.makeText(context, "Создаю контейнер игры...", Toast.LENGTH_SHORT).show();
                return;
            }
            applySettings(context, c);
            Intent intent = new Intent(context, XServerDisplayActivity.class);
            intent.putExtra("container_id", c.id);
            intent.putExtra("exec_path", exePath);
            if (args != null && !args.isEmpty()) intent.putExtra("exec_args", args);
            intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
            context.startActivity(intent);
        } catch (Exception e) {
            Toast.makeText(context, "Не удалось запустить: " + e.getMessage(), Toast.LENGTH_LONG).show();
        }
    }

    public static String findExeNamed(String mustHave, String mustNotHave) {
        for (String path : findExeFiles()) {
            String name = new File(path).getName().toLowerCase();
            if (mustHave != null && !name.contains(mustHave)) continue;
            if (mustNotHave != null && name.contains(mustNotHave)) continue;
            return path;
        }
        return null;
    }

    public static void launchHost(Context context) {
        String path = findExeNamed("srv", null);
        if (path == null) path = findExeNamed("server", null);
        if (path == null) {
            Toast.makeText(context, "Сервер (например teeworlds_srv.exe) не найден в папке игры", Toast.LENGTH_LONG).show();
            return;
        }
        Toast.makeText(context, "Поднимаю сервер: " + new File(path).getName(), Toast.LENGTH_SHORT).show();
        launchGame(context, path, null);
    }

    public static void launchJoin(Context context, String address) {
        String path = findExeNamed("teeworlds", "srv");
        if (path == null) path = findExeNamed("teeworlds", "server");
        if (path == null) {
            Toast.makeText(context, "teeworlds.exe не найден в папке игры", Toast.LENGTH_LONG).show();
            return;
        }
        prefs(context).edit().putString("lan_addr", address).apply();
        String q = String.valueOf((char) 34);
        launchGame(context, path, q + "connect " + address + q);
    }'''
patch(SETUP, OLD, NEW)
print('LAN mod part D: OK')
