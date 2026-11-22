from animator_tool import ui
from animator_tool import animator
from maya import cmds

tool_window = None

def on_generate():
    print("yo")
    if tool_window is not None:
        animator.generate_animation(tool_window)

def main():
    global tool_window
    try:
        tool_window.close()
    except Exception:
        pass
    tool_window = ui.RandomAnimationGenerator()
    tool_window.build_ui()
    tool_window.generate.clicked.connect(on_generate)

    tool_window.show()

main()