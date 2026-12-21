#!/usr/bin/env python3
# Witcher Exe Picker part B: launcher + strings
import os, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
JAVA = os.path.join(SRC, 'app/src/main/java/com/winlator')
WLA = os.path.join(JAVA, 'WitcherLauncherActivity.java')
STR = os.path.join(SRC, 'app/src/main/res/values/strings.xml')
def patch(path, old, new):
    t = open(path, encoding='utf-8').read()
    assert t.count(old) == 1, 'anchor not found in ' + os.path.basename(path) + ': ' + old[:50]
    open(path, 'w', encoding='utf-8').write(t.replace(old, new, 1))
    print('patched:', os.path.basename(path))
patch(WLA, '        WitcherSetup.launchGame(this);',
      """        if (WitcherSetup.prefs(this).getString(WitcherSetup.KEY_EXE, null) == null) {
            WitcherSetup.pickExe(this);
            return;
        }
        WitcherSetup.launchGame(this);""")
patch(WLA, '        btnPlay.setOnClickListener(v -> onPlay());',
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
patch(STR, 'Witcher Launcher', 'Witcher Gold Edition')
print('Exe Picker part B: OK')
