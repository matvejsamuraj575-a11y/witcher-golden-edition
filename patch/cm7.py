#!/usr/bin/env python3
# Game Launcher: rename, subtitle, DX-wrapper picker, +Gladio, remove SERV
import os, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
JAVA = os.path.join(SRC, 'app/src/main/java/com/winlator')
LAY = os.path.join(SRC, 'app/src/main/res/layout/activity_witcher_launcher.xml')
WLA = os.path.join(JAVA, 'WitcherLauncherActivity.java')
SETUP = os.path.join(JAVA, 'WitcherSetup.java')
NL = chr(10)
def patch(path, old, new):
    t = open(path, encoding='utf-8').read()
    assert t.count(old) == 1, 'anchor not found: ' + old[:60]
    open(path, 'w', encoding='utf-8').write(t.replace(old, new, 1))
    print('patched:', os.path.basename(path))
patch(os.path.join(SRC, 'app/src/main/res/values/strings.xml'), 'app_name">Witcher Gold Edition<', 'app_name">Game Launcher<')
patch(LAY, 'android:text="ENHANCED EDITION"', 'android:text="ЛАУНЧЕР ВЕДЬМАКА"')
HOST_BTN = '<Button android:id="@+id/BtnHost" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="10dp" android:text="СЕРВЕР" android:fontFamily="serif" android:textAllCaps="true" android:textColor="#e6dcc4" android:textSize="17sp" android:letterSpacing="0.2" android:background="@android:color/transparent" />'
patch(LAY, HOST_BTN, '')
OLD4 = 'private static final String[] DRIVERS = {"turnip", "vortek", "zink", "virgl"};' + NL + '    private static final String[] DRIVER_LABELS = {"Turnip (Vulkan, рекомендуется)", "Vortek", "Zink (OpenGL)", "VirGL"};'
NEW4 = 'private static final String[] DRIVERS = {"turnip", "vortek", "zink", "virgl", "gladio"};' + NL + '    private static final String[] DRIVER_LABELS = {"Turnip (Vulkan, рекомендуется)", "Vortek (Vulkan)", "Zink (OpenGL)", "VirGL (OpenGL)", "Gladio (OpenGL)"};' + NL + '    private static final String[] WRAPPERS = {"dxvk", "wined3d"};' + NL + '    private static final String[] WRAPPER_LABELS = {"DXVK (Vulkan, Proton-сборка)", "WineD3D (OpenGL)"};'
patch(WLA, OLD4, NEW4)
patch(WLA, 'private Spinner spinnerDriver;', 'private Spinner spinnerDriver;' + NL + '    private Spinner spinnerWrapper;')
HOST_JAVA = 'Button btnHost = findViewById(R.id.BtnHost);' + NL + '        btnHost.setOnClickListener(v -> WitcherSetup.launchHost(this));' + NL + '        Button btnJoin = findViewById(R.id.BtnJoin);'
patch(WLA, HOST_JAVA, 'Button btnJoin = findViewById(R.id.BtnJoin);')
patch(WLA, 'btnInstall = findViewById(R.id.BtnInstall);', 'btnInstall = findViewById(R.id.BtnInstall);' + NL + '        spinnerWrapper = findViewById(R.id.SpinnerWrapper);')
patch(WLA, 'spinnerDriver.setAdapter(drvAdapter);', 'spinnerDriver.setAdapter(drvAdapter);' + NL + '        ArrayAdapter<String> wrapAdapter = new ArrayAdapter<>(this, android.R.layout.simple_spinner_item, WRAPPER_LABELS);' + NL + '        wrapAdapter.setDropDownViewResource(android.R.layout.simple_spinner_dropdown_item);' + NL + '        spinnerWrapper.setAdapter(wrapAdapter);')
patch(WLA, 'int resIdx = 0, drvIdx = 0;', 'int resIdx = 0, drvIdx = 0, wrapIdx = 0;')
patch(WLA, 'String savedDrv = WitcherSetup.prefs(this).getString(WitcherSetup.KEY_DRIVER, "turnip");', 'String savedDrv = WitcherSetup.prefs(this).getString(WitcherSetup.KEY_DRIVER, "turnip");' + NL + '        String savedWrap = WitcherSetup.prefs(this).getString(WitcherSetup.KEY_DXWRAPPER, "dxvk");')
patch(WLA, 'for (int i = 0; i < DRIVERS.length; i++) if (DRIVERS[i].equals(savedDrv)) drvIdx = i;', 'for (int i = 0; i < DRIVERS.length; i++) if (DRIVERS[i].equals(savedDrv)) drvIdx = i;' + NL + '        for (int i = 0; i < WRAPPERS.length; i++) if (WRAPPERS[i].equals(savedWrap)) wrapIdx = i;')
patch(WLA, 'spinnerDriver.setSelection(drvIdx, false);', 'spinnerDriver.setSelection(drvIdx, false);' + NL + '        spinnerWrapper.setSelection(wrapIdx, false);')
patch(WLA, 'spinnerDriver.setOnItemSelectedListener(null);', 'spinnerDriver.setOnItemSelectedListener(null);' + NL + '        spinnerWrapper.setOnItemSelectedListener(null);')
DRIVER_L = '        spinnerDriver.setOnItemSelectedListener(new android.widget.AdapterView.OnItemSelectedListener() {' + NL + '            @Override public void onItemSelected(android.widget.AdapterView<?> p, android.view.View v, int pos, long id) {' + NL + '                WitcherSetup.prefs(WitcherLauncherActivity.this).edit()' + NL + '                        .putString(WitcherSetup.KEY_DRIVER, DRIVERS[pos]).apply();' + NL + '            }' + NL + '            @Override public void onNothingSelected(android.widget.AdapterView<?> p) {}' + NL + '        });'
WRAP_L = '        spinnerWrapper.setOnItemSelectedListener(new android.widget.AdapterView.OnItemSelectedListener() {' + NL + '            @Override public void onItemSelected(android.widget.AdapterView<?> p, android.view.View v, int pos, long id) {' + NL + '                WitcherSetup.prefs(WitcherLauncherActivity.this).edit()' + NL + '                        .putString(WitcherSetup.KEY_DXWRAPPER, WRAPPERS[pos]).apply();' + NL + '            }' + NL + '            @Override public void onNothingSelected(android.widget.AdapterView<?> p) {}' + NL + '        });'
patch(WLA, DRIVER_L, DRIVER_L + NL + WRAP_L)
patch(SETUP, 'public static final String KEY_DRIVER = "graphics_driver";', 'public static final String KEY_DRIVER = "graphics_driver";' + NL + '    public static final String KEY_DXWRAPPER = "dx_wrapper";')
patch(SETUP, 'c.setDXWrapper("DXVK");', 'c.setDXWrapper(p.getString(KEY_DXWRAPPER, "dxvk"));')
patch(SETUP, 'data.put("dxwrapper", "DXVK");', 'data.put("dxwrapper", p.getString(KEY_DXWRAPPER, "dxvk"));')
SPIN = '<Spinner android:id="@+id/SpinnerDriver" android:layout_width="240dp" android:layout_height="wrap_content" android:layout_marginTop="6dp" android:background="@drawable/spinner_bg" />'
LABEL = '<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="DX-СЛОЙ (PROTON)" android:fontFamily="serif" android:textColor="#8a7a52" android:textSize="11sp" android:letterSpacing="0.2" />'
NEW_SPIN = SPIN + NL + '        ' + LABEL + NL + '        <Spinner android:id="@+id/SpinnerWrapper" android:layout_width="240dp" android:layout_height="wrap_content" android:layout_marginTop="6dp" android:background="@drawable/spinner_bg" />'
patch(LAY, SPIN, NEW_SPIN)
assert 'SpinnerWrapper' in open(LAY, encoding='utf-8').read()
assert 'BtnHost' not in open(LAY, encoding='utf-8').read()
assert open(WLA, encoding='utf-8').read().count('R.id.BtnHost') == 0
assert open(WLA, encoding='utf-8').read().count('R.id.SpinnerWrapper') == 1
assert 'KEY_DXWRAPPER' in open(SETUP, encoding='utf-8').read()
print('Game Launcher mod: OK')
