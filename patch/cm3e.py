#!/usr/bin/env python3
# Witcher LAN mod part E: кнопки СЕРВЕР и ПОДКЛЮЧИТЬСЯ в layout
import os, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
LAY = os.path.join(SRC, 'app/src/main/res/layout/activity_witcher_launcher.xml')
def patch(path, old, new):
    t = open(path, encoding='utf-8').read()
    assert t.count(old) == 1, 'anchor not found: ' + old[:60]
    open(path, 'w', encoding='utf-8').write(t.replace(old, new, 1))
    print('patched:', os.path.basename(path))
OLD = '<Button' + chr(10) + '            android:id="@+id/BtnInstall'
NEW = """<LinearLayout
            android:layout_width="260dp"
            android:layout_height="wrap_content"
            android:orientation="horizontal"
            android:layout_marginTop="8dp">

            <Button
                android:id="@+id/BtnHost"
                android:layout_width="0dp"
                android:layout_weight="1"
                android:layout_height="wrap_content"
                android:text="СЕРВЕР"
                android:textColor="#d9a63f"
                android:textSize="12sp"
                android:background="@drawable/btn_dark" />

            <Button
                android:id="@+id/BtnJoin"
                android:layout_width="0dp"
                android:layout_weight="1"
                android:layout_height="wrap_content"
                android:layout_marginLeft="6dp"
                android:text="ПОДКЛЮЧИТЬСЯ"
                android:textColor="#d9a63f"
                android:textSize="12sp"
                android:background="@drawable/btn_dark" />
        </LinearLayout>

        <Button
            android:id="@+id/BtnInstall"""
patch(LAY, OLD, NEW)
print('LAN mod part E: OK')
