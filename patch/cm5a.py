  #!/usr/bin/env python3
# Witcher menu style: layout в стиле главного меню The Witcher 1
import os, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
LAY = os.path.join(SRC, 'app/src/main/res/layout/activity_witcher_launcher.xml')
XML = r'''<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent">
<ImageView android:layout_width="match_parent" android:layout_height="match_parent" android:src="@drawable/witcher_bg" android:scaleType="centerCrop" android:importantForAccessibility="no" />
<View android:layout_width="match_parent" android:layout_height="match_parent" android:background="#59000000" />
<LinearLayout android:layout_width="match_parent" android:layout_height="match_parent" android:orientation="vertical" android:gravity="center_horizontal" android:paddingLeft="24dp" android:paddingRight="24dp" android:paddingTop="30dp" android:paddingBottom="16dp">
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="THE WITCHER" android:fontFamily="serif" android:textColor="#d9a63f" android:textSize="30sp" android:letterSpacing="0.22" />
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="ENHANCED EDITION" android:fontFamily="serif" android:textColor="#8a7a52" android:textSize="12sp" android:letterSpacing="0.3" android:layout_marginTop="4dp" />
<ImageView android:layout_width="240dp" android:layout_height="240dp" android:src="@drawable/witcher_medallion_menu" android:contentDescription="Медальон" android:layout_marginTop="10dp" />
<TextView android:id="@+id/StatusText" android:layout_width="wrap_content" android:layout_height="wrap_content" android:fontFamily="serif" android:textColor="#cfc4a8" android:textSize="13sp" android:layout_marginTop="8dp" android:gravity="center" />
<LinearLayout android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="1" android:orientation="vertical" android:gravity="center">
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="ГРАФИКА" android:fontFamily="serif" android:textColor="#8a7a52" android:textSize="11sp" android:letterSpacing="0.2" />
<Spinner android:id="@+id/SpinnerResolution" android:layout_width="240dp" android:layout_height="wrap_content" android:layout_marginTop="4dp" android:background="@drawable/spinner_bg" />
<Spinner android:id="@+id/SpinnerDriver" android:layout_width="240dp" android:layout_height="wrap_content" android:layout_marginTop="6dp" android:background="@drawable/spinner_bg" />
<Button android:id="@+id/BtnPlay" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="16dp" android:text="ИГРАТЬ" android:fontFamily="serif" android:textAllCaps="true" android:textColor="#ffffff" android:textSize="24sp" android:letterSpacing="0.25" android:background="@android:color/transparent" />
<Button android:id="@+id/BtnController" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="10dp" android:text="ГЕЙМПАД" android:fontFamily="serif" android:textAllCaps="true" android:textColor="#e6dcc4" android:textSize="17sp" android:letterSpacing="0.2" android:background="@android:color/transparent" />
<Button android:id="@+id/BtnInstall" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="10dp" android:text="УСТАНОВИТЬ СИСТЕМНЫЕ ФАЙЛЫ" android:fontFamily="serif" android:textAllCaps="true" android:textColor="#b3a682" android:textSize="14sp" android:letterSpacing="0.12" android:background="@android:color/transparent" />
<Button android:id="@+id/BtnAdvanced" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="10dp" android:text="РАСШИРЕННЫЕ НАСТРОЙКИ" android:fontFamily="serif" android:textAllCaps="true" android:textColor="#8a7a52" android:textSize="12sp" android:letterSpacing="0.12" android:background="@android:color/transparent" />
</LinearLayout>
</LinearLayout>
</FrameLayout>'''
open(LAY, 'w', encoding='utf-8').write(XML)
print('Menu style layout: OK')
