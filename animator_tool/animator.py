import random
from animator_tool import ui
from maya import cmds

def generate_animation(tool_window):

    verify_min_and_max_values(tool_window)

    if tool_window.duration.value() < tool_window.step.value() * 2:
        ui.error("Oops! Duration should be at least twice the value of Step.")
        return

    if tool_window.step.value() > tool_window.duration.value():

        ui.error("Oops! Step can't be greater than Duration.")
        return

    else:

        selection = cmds.ls(selection=True, long=True)

        if not selection:

            ui.error("Oops! Please select at least one object.")
            return

        cmds.cutKey(selection, clear=True)

        cmds.undoInfo(openChunk=True)
        
        first_and_last_keyframe = None

        try:

            repeat = int(tool_window.duration.value()/tool_window.step.value())

            if repeat >= 2:

                first_and_last_keyframe = get_first_and_last_keyframe(tool_window, selection, 0)
                repeat = repeat - 1

        except ZeroDivisionError:

            ui.error("Oops! Duration and Step must be greater than 0.")
            return

        finally:

            try:

                cmds.playbackOptions(min=0, max=tool_window.duration.value())

                time = tool_window.step.value()

                for loop in range(repeat):

                    generate_keyframe(tool_window, selection, time)

                    time = time + tool_window.step.value()

                if first_and_last_keyframe is not None:

                    set_last_keyframe(tool_window, selection, first_and_last_keyframe)

            finally:

                cmds.undoInfo(closeChunk=True)

def get_first_and_last_keyframe(tool_window, selection, time):
    first_and_last_keyframe = generate_keyframe(tool_window, selection, time)
    return first_and_last_keyframe


def generate_keyframe(tool_window, selection, time):
    (
    translate_x_value,
    translate_y_value,
    translate_z_value,
    rotate_x_value,
    rotate_y_value,
    rotate_z_value,
    scale_x_value,
    scale_y_value,
    scale_z_value,
    ) = generate_random_values(tool_window)

    cmds.setKeyframe(selection, attribute="translateX", value=translate_x_value, time=time)
    cmds.setKeyframe(selection, attribute="translateY", value=translate_y_value, time=time)
    cmds.setKeyframe(selection, attribute="translateZ", value=translate_z_value, time=time)

    cmds.setKeyframe(selection, attribute="rotateX", value=rotate_x_value, time=time)
    cmds.setKeyframe(selection, attribute="rotateY", value=rotate_y_value, time=time)
    cmds.setKeyframe(selection, attribute="rotateZ", value=rotate_z_value, time=time)

    cmds.setKeyframe(selection, attribute="scaleX", value=scale_x_value, time=time)
    cmds.setKeyframe(selection, attribute="scaleY", value=scale_y_value, time=time)
    cmds.setKeyframe(selection, attribute="scaleZ", value=scale_z_value, time=time)

    return (
        translate_x_value,
        translate_y_value,
        translate_z_value,
        rotate_x_value,
        rotate_y_value,
        rotate_z_value,
        scale_x_value,
        scale_y_value,
        scale_z_value,
    )

def generate_random_values(tool_window):

    # Generates random translate values
    translate_x_value = random.randint(tool_window.translate_min_x.value(), tool_window.translate_max_x.value())
    translate_y_value = random.randint(tool_window.translate_min_y.value(), tool_window.translate_max_y.value())
    translate_z_value = random.randint(tool_window.translate_min_z.value(), tool_window.translate_max_z.value())

    # Generates random rotation values
    rotate_x_value = random.randint(tool_window.rotate_min_x.value(), tool_window.rotate_max_x.value())
    rotate_y_value = random.randint(tool_window.rotate_min_y.value(), tool_window.rotate_max_y.value())
    rotate_z_value = random.randint(tool_window.rotate_min_z.value(), tool_window.rotate_max_z.value())  

    # Generates random rotation values
    scale_x_value = random.randint(tool_window.scale_min_x.value(), tool_window.scale_max_x.value())
    scale_y_value = random.randint(tool_window.scale_min_y.value(), tool_window.scale_max_y.value())
    scale_z_value = random.randint(tool_window.scale_min_z.value(), tool_window.scale_max_z.value())   

    return (
        translate_x_value,
        translate_y_value,
        translate_z_value,
        rotate_x_value,
        rotate_y_value,
        rotate_z_value,
        scale_x_value,
        scale_y_value,
        scale_z_value,
    )

def set_last_keyframe(tool_window, selection, first_and_last_keyframe):
    (
        translate_x_value,
        translate_y_value,
        translate_z_value,
        rotate_x_value,
        rotate_y_value,
        rotate_z_value,
        scale_x_value,
        scale_y_value,
        scale_z_value,
    ) = first_and_last_keyframe

    time = tool_window.duration.value()

    cmds.setKeyframe(selection, attribute="translateX", value=translate_x_value, time=time)
    cmds.setKeyframe(selection, attribute="translateY", value=translate_y_value, time=time)
    cmds.setKeyframe(selection, attribute="translateZ", value=translate_z_value, time=time)

    cmds.setKeyframe(selection, attribute="rotateX", value=rotate_x_value, time=time)
    cmds.setKeyframe(selection, attribute="rotateY", value=rotate_y_value, time=time)
    cmds.setKeyframe(selection, attribute="rotateZ", value=rotate_z_value, time=time)

    cmds.setKeyframe(selection, attribute="scaleX", value=scale_x_value, time=time)
    cmds.setKeyframe(selection, attribute="scaleY", value=scale_y_value, time=time)
    cmds.setKeyframe(selection, attribute="scaleZ", value=scale_z_value, time=time)

def verify_min_and_max_values(tool_window):
    if (
        tool_window.translate_min_x.value() > tool_window.translate_max_x.value()
        or tool_window.translate_min_y.value() > tool_window.translate_max_y.value()
        or tool_window.translate_min_z.value() > tool_window.translate_max_z.value()
        or tool_window.rotate_min_x.value() > tool_window.rotate_max_x.value()
        or tool_window.rotate_min_y.value() > tool_window.rotate_max_y.value()
        or tool_window.rotate_min_z.value() > tool_window.rotate_max_z.value()
        or tool_window.scale_min_x.value() > tool_window.scale_max_x.value()
        or tool_window.scale_min_y.value() > tool_window.scale_max_y.value()
        or tool_window.scale_min_z.value() > tool_window.scale_max_z.value()
    ):
        ui.error("Oops! A Min value can't be greater than its Max value.")
        return