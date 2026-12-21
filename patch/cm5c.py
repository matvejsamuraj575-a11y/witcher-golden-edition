#!/usr/bin/env python3
# Witcher menu style: кнопки СЕРВЕР и ПОДКЛЮЧИТЬСЯ в аутентичном меню
import os, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
LAY = os.path.join(SRC, 'app/src/main/res/layout/activity_witcher_launcher.xml')
t = open(LAY, encoding='utf-8').read()
def btn(idname, label, size):
    return '<Button android:id="@+id/' + idname + '" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="10dp" android:text="' + label + '" android:fontFamily="serif" android:textAllCaps="true" android:textColor="#e6dcc4" android:textSize="' + size + 'sp" android:letterSpacing="0.2" android:background="@android:color/transparent" />'
OLD = '<Button android:id="@+id/BtnController"'
NEW = btn('BtnHost', 'СЕРВЕР', '17') + chr(10) + btn('BtnJoin', 'ПОДКЛЮЧИТЬСЯ', '17') + chr(10) + OLD
assert t.count(OLD) == 1, 'anchor not found: BtnController'
open(LAY, 'w', encoding='utf-8').write(t.replace(OLD, NEW, 1))
print('Menu style LAN buttons: OK')
