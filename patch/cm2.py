#!/usr/bin/env python3
import os, sys

SRC = sys.argv[1] if len(sys.argv) > 1 else "app-src"
SETUP = os.path.join(SRC, "app/src/main/java/com/winlator/WitcherSetup.java")

METHOD = """
    public static void controllerSetup(Context context) {
        try {
            java.util.ArrayList<ExternalController> list = ExternalController.getControllers();
            if (list.isEmpty()) { Toast.makeText(context, "Подключи геймпад по Bluetooth и нажми ещё раз", Toast.LENGTH_LONG).show(); return; }
            ExternalController c = list.get(0);
            InputControlsManager icm = new InputControlsManager(context);
            ControlsProfile profile = null;
            for (ControlsProfile p : icm.getProfiles()) if ("Witcher Gamepad".equals(p.getName())) { profile = p; break; }
            if (profile == null) { profile = icm.createProfile("Witcher Gamepad"); applyDefaultBindings(profile.addController(c.getId())); profile.save(); }
            else if (profile.getController(c.getId()) == null) { applyDefaultBindings(profile.addController(c.getId())); profile.save(); }
            prefs(context).edit().putInt("controls_profile_id", profile.id).apply();
            context.startActivity(new Intent(context, ExternalControllerBindingsActivity.class).putExtra("profile_id", profile.id).putExtra("controller_id", c.getId()).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK));
        } catch (Exception e) { Toast.makeText(context, "Ошибка: " + e.getMessage(), Toast.LENGTH_LONG).show(); }
    }

    private static void applyDefaultBindings(ExternalController c) {
        String spec = "A:MOUSE_LEFT_BUTTON;B:KEY_I;X:KEY_E;Y:KEY_C;L1:KEY_1;R1:KEY_2;L2:MOUSE_RIGHT_BUTTON;R2:KEY_SHIFT_L;SELECT:KEY_M;START:KEY_J;L3:KEY_TAB;R3:KEY_Z;XA:KEY_A;XD:KEY_D;YA:KEY_W;YD:KEY_S;ZL:MOUSE_MOVE_LEFT;ZR:MOUSE_MOVE_RIGHT;RU:MOUSE_MOVE_UP;RD:MOUSE_MOVE_DOWN";
        for (String part : spec.split(";")) {
            int i = part.indexOf(58);
            addBind(c, codeFor(part.substring(0, i)), Binding.valueOf(part.substring(i + 1)));
        }
    }

    private static int codeFor(String k) {
        if (k.equals("XA")) return ExternalControllerBinding.AXIS_X_NEGATIVE;
        if (k.equals("XD")) return ExternalControllerBinding.AXIS_X_POSITIVE;
        if (k.equals("YA")) return ExternalControllerBinding.AXIS_Y_NEGATIVE;
        if (k.equals("YD")) return ExternalControllerBinding.AXIS_Y_POSITIVE;
        if (k.equals("ZL")) return ExternalControllerBinding.AXIS_Z_NEGATIVE;
        if (k.equals("ZR")) return ExternalControllerBinding.AXIS_Z_POSITIVE;
        if (k.equals("RU")) return ExternalControllerBinding.AXIS_RZ_NEGATIVE;
        if (k.equals("RD")) return ExternalControllerBinding.AXIS_RZ_POSITIVE;
        return android.view.KeyEvent.keyCodeFromString("KEYCODE_BUTTON_" + k);
    }

    private static void addBind(ExternalController c, int keyCode, Binding b) {
        for (int i = 0; i < c.getControllerBindingCount(); i++) {
            if (c.getControllerBindingAt(i).getKeyCodeForAxis() == keyCode) return;
        }
        ExternalControllerBinding ecb = new ExternalControllerBinding();
        ecb.setKeyCode(keyCode);
        ecb.setBinding(b);
        c.addControllerBinding(ecb);
    }
"""

def patch(old, new):
    t = open(SETUP, encoding="utf-8").read()
    assert t.count(old) == 1, "anchor not found in WitcherSetup.java: " + old[:40]
    open(SETUP, "w", encoding="utf-8").write(t.replace(old, new, 1))
    print("patched: WitcherSetup.java")

patch("import android.content.Context;\nimport android.content.Intent;\nimport android.content.SharedPreferences;\nimport android.widget.Toast;",
      "import android.content.Context;\nimport android.content.Intent;\nimport android.content.SharedPreferences;\nimport android.widget.Toast;\nimport android.view.KeyEvent;\nimport com.winlator.inputcontrols.*;")
patch("        } catch (Exception e) {}\n    }\n}",
      "        } catch (Exception e) {}\n    }\n" + METHOD + "}")
print("Controller Mod part 2: OK")

print("Controller Mod part 2: OK")
