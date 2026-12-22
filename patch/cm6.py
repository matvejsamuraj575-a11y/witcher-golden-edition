#!/usr/bin/env python3
# Witcher settings: пункт НАСТРОЙКИ WINLATOR открывает полный интерфейс Winlator
import os, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
LAY = os.path.join(SRC, 'app/src/main/res/layout/activity_witcher_launcher.xml')
t = open(LAY, encoding='utf-8').read()
OLD = 'android:text="РАСШИРЕННЫЕ НАСТРОЙКИ"'
NEW = 'android:text="НАСТРОЙКИ WINLATOR"'
assert t.count(OLD) == 1, 'anchor not found: BtnAdvanced label'
open(LAY, 'w', encoding='utf-8').write(t.replace(OLD, NEW, 1))
print('Winlator settings button: OK')
