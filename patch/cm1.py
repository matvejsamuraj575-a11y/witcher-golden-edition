#!/usr/bin/env python3
# Witcher Controller Mod, part 1: XServerDisplayActivity + launcher button.
import os, sys

SRC = sys.argv[1] if len(sys.argv) > 1 else "app-src"
JAVA = os.path.join(SRC, "app/src/main/java/com/winlator")
XSDA = os.path.join(JAVA, "XServerDisplayActivity.java")
WLA = os.path.join(JAVA, "WitcherLauncherActivity.java")
LAY = os.path.join(SRC, "app/src/main/res/layout/activity_witcher_launcher.xml")

def patch(path, old, new):
    t = open(path, encoding="utf-8").read()
    assert t.count(old) == 1, "anchor not found in " + os.path.basename(path)
    open(path, "w", encoding="utf-8").write(t.replace(old, new, 1))
    print("patched:", os.path.basename(path))

patch(XSDA,
    "        return !winHandler.onGenericMotionEvent(event) && !touchpadView.onExternalMouseEvent(event) && super.dispatchGenericMotionEvent(event);",
    "        return (!inputControlsView.onGenericMotionEvent(event) && !winHandler.onGenericMotionEvent(event) && !touchpadView.onExternalMouseEvent(event) && super.dispatchGenericMotionEvent(event));")

patch(XSDA,
    "        if (MainActivity.DEBUG_MODE) rootView.addView(AppUtils.createDebugMsgTextView(this));",
    """        if (shortcut == null) {
            android.content.SharedPreferences wprefs = getSharedPreferences("witcher_launcher", MODE_PRIVATE);
            int wcpId = wprefs.getInt("controls_profile_id", 0);
            if (wcpId > 0) {
                ControlsProfile witcherProfile = inputControlsManager.getProfile(wcpId);
                if (witcherProfile != null) showInputControls(witcherProfile);
            }
        }

        if (MainActivity.DEBUG_MODE) rootView.addView(AppUtils.createDebugMsgTextView(this));""")

patch(WLA,
    "        btnAdvanced.setOnClickListener(v ->\n                startActivity(new Intent(this, MainActivity.class)));",
    """        btnAdvanced.setOnClickListener(v ->
                startActivity(new Intent(this, MainActivity.class)));

        Button btnController = findViewById(R.id.BtnController);
        btnController.setOnClickListener(v -> WitcherSetup.controllerSetup(this));""")

patch(LAY,
    '        <Button\n            android:id="@+id/BtnInstall',
    "\n".join([
        '        <Button',
        '            android:id="@+id/BtnController"',
        '            android:layout_width="260dp"',
        '            android:layout_height="wrap_content"',
        '            android:text="Геймпад: подключить"',
        '            android:textColor="#d9a63f"',
        '            android:textSize="13sp"',
        '            android:layout_marginTop="8dp"',
        '            android:background="@drawable/btn_dark" />',
        '',
        '        <Button',
        '            android:id="@+id/BtnInstall'
    ]))

print("Controller Mod part 1: OK")
