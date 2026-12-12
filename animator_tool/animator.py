import random
from animator_tool import ui
from maya import cmds

def generate_animation(tool_window):

    # Arrête la fonction si une des vérifications échoue
    if not verify(tool_window):
        return

    # Si tout est ok, on continue
    else:
        # maya_selection garde en mémoire tous les éléments sélectionnés dans maya
        maya_selection = cmds.ls(selection=True, long=True)

        # Initie non_mesh_selected à False
        non_mesh_selected = False

        # Vérifie que tous les éléments de maya_selection sont des mesh
        for selection in maya_selection:

            shapes = cmds.listRelatives(selection, shapes=True)
            if not shapes or cmds.objectType(shapes[0]) != "mesh":
                non_mesh_selected = True

        # Si un des éléments n'était pas un mesh, on affiche un warning, mais on continue le code quand même
        if non_mesh_selected:
            ui.error("Something other than a polygon mesh was selected, which may cause problems.")

        # Permet le ctrl + z
        cmds.undoInfo(openChunk=True)

        try:

            # For each loop qui va créer les animations sur chaque objet sélectionné
            for selection in maya_selection:

                # Reset l'animation s'il y en avait une
                cmds.cutKey(selection, clear=True)

                # Initie first_and_last_keyframe à None parce que je dois vérifier if not None plus tard
                first_and_last_keyframe = None

                # Initie repeat et vérifie qu'il y a plus que deux keyframes
                try:
                    # Repeat est le nombre de nombre de keyframe que la loop va créer
                    repeat =  int(tool_window.duration.value()/tool_window.step.value())

                    # L'animation ne peut pas faire de boucle parfaite s'il n'y a pas au moins deux keyframes
                    if repeat >= 2:

                        # Crée et garde en mémoire la première keyframe pour la réutiliser à la fin
                        first_and_last_keyframe = get_first_and_last_keyframe(tool_window, selection, 0)

                        # Repeat -1 parce qu'on va faire quelque chose de différent pour la dernière keyframe
                        repeat = repeat - 1

                # Vérifie que la valeur de Duration est plus grande que celle de Step
                except ZeroDivisionError:

                    ui.error("Oops! Duration and Step must be greater than 0.")
                    return

                finally:

                        # Utilise la valeur de Duration pour définir la durée de l'animation dans maya
                        cmds.playbackOptions(min=0, max=tool_window.duration.value())

                        # Initie time à la valeur de Step pour l'utiliser dans ma loop
                        time = tool_window.step.value()

                        # For loop qui crée les keyframes
                        for loop in range(repeat):

                            # Crée une nouvelle keyframe
                            generate_keyframe(tool_window, selection, time)

                            # Ajoute la valeur de Step à time pour que la prochaine keyframe soit au bon endroit
                            time = time + tool_window.step.value()

                        # Vérifie first_and_last_keyframe après la loop pour répéter la première keyframe
                        if first_and_last_keyframe is not None:

                            # Répète la première keyframe à la fin pour créer une boucle parfaite
                            set_last_keyframe(tool_window, selection, first_and_last_keyframe)

        finally:

            # Ferme le ctrl + z après la for each loop pour que tous les objets animés puisse être annulés en même temps
            cmds.undoInfo(closeChunk=True)

def get_first_and_last_keyframe(tool_window, selection, time):

    # Génère une keyframe et la garde stocké dans first_and_last_keyframe pour plus tard
    first_and_last_keyframe = generate_keyframe(tool_window, selection, time)

    # Retourne first_and_last_keyframe pour que la valeur soit gardé en mémoire dans la for each loop ci-haut
    return first_and_last_keyframe


def generate_keyframe(tool_window, selection, time):

    # Génère des valeurs aléatoires et les garde en mémoire dans values
    values = generate_random_values(tool_window)

    # Envoie les valeurs générées à apply_generated_keyframe pour créer la keyframe
    apply_generated_keyframe(selection, time, values)

    # Retourne les valeurs générées pour permettre à get_first_and_last_keyframe de les garder en mémoire
    return values

def apply_generated_keyframe(selection, time, values):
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
    ) = values
    # Extrait les variables contenues dans values pour les utiliser dans la fonction

    # Utilise les valeurs transmises pour créer des keyframes
    cmds.setKeyframe(selection, attribute="translateX", value=translate_x_value, time=time)
    cmds.setKeyframe(selection, attribute="translateY", value=translate_y_value, time=time)
    cmds.setKeyframe(selection, attribute="translateZ", value=translate_z_value, time=time)

    cmds.setKeyframe(selection, attribute="rotateX", value=rotate_x_value, time=time)
    cmds.setKeyframe(selection, attribute="rotateY", value=rotate_y_value, time=time)
    cmds.setKeyframe(selection, attribute="rotateZ", value=rotate_z_value, time=time)

    cmds.setKeyframe(selection, attribute="scaleX", value=scale_x_value, time=time)
    cmds.setKeyframe(selection, attribute="scaleY", value=scale_y_value, time=time)
    cmds.setKeyframe(selection, attribute="scaleZ", value=scale_z_value, time=time)

def generate_random_values(tool_window):

    # Génère des valeurs random pour les translations
    translate_x_value = random.randint(tool_window.translate_min_x.value(), tool_window.translate_max_x.value())
    translate_y_value = random.randint(tool_window.translate_min_y.value(), tool_window.translate_max_y.value())
    translate_z_value = random.randint(tool_window.translate_min_z.value(), tool_window.translate_max_z.value())

    # Génère des valeurs random pour les rotations
    rotate_x_value = random.randint(tool_window.rotate_min_x.value(), tool_window.rotate_max_x.value())
    rotate_y_value = random.randint(tool_window.rotate_min_y.value(), tool_window.rotate_max_y.value())
    rotate_z_value = random.randint(tool_window.rotate_min_z.value(), tool_window.rotate_max_z.value())  

    # Génère des valeurs random pour les scales
    scale_x_value = random.randint(tool_window.scale_min_x.value(), tool_window.scale_max_x.value())
    scale_y_value = random.randint(tool_window.scale_min_y.value(), tool_window.scale_max_y.value())
    scale_z_value = random.randint(tool_window.scale_min_z.value(), tool_window.scale_max_z.value())   

    # Retourne les valeurs pour que generate_keyframe les utilise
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

    # Réapplique les valeurs du premier keyframe à la fin de l'animation pour faire une boucle parfaite
    apply_generated_keyframe(selection, tool_window.duration.value(), first_and_last_keyframe)

def verify(tool_window):

    # Vérifie toutes les valeurs Min / Max pour s'assurer que Max soit toujours plus grand que Min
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
        return False

    # Vérifie que la valeur de Duration est au moins deux fois plus grande que celle de Step (sinon ça crée des problèmes)
    if tool_window.duration.value() < tool_window.step.value() * 2:
        ui.error("Oops! Duration should be at least twice the value of Step.")
        return False

    # Vérifie que la valeur de Step n'est pas plus grande que celle de Duration
    if tool_window.step.value() > tool_window.duration.value():

        ui.error("Oops! Step can't be greater than Duration.")
        return False

    # Vérifie qu'au moins un objet est sélectionné dans maya
    if not cmds.ls(selection=True, long=True):

        ui.error("Oops! Please select at least one object.")
        return False

    # Retourne True s'il n'y a pas d'erreur
    return True
# correction