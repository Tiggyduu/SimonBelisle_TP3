from animator_tool import ui, animator
# Importe ui.py et animator.py à partir du dossier

# Initie tool_window à None pour que le if tool_window: puisse détecter si une fenêtre existe déjà
tool_window = None

def on_generate():

    # Utilise animator.py pour générer l'animation et envoie une référence à tool_window
    animator.generate_animation(tool_window)

def main():

    # Prend la variable tool_window du début pour la modifier dans la fonction (sinon main aurait créé une variable locale)
    global tool_window

    # Ferme la fenêtre tool_window si elle existe
    if tool_window is not None:
        tool_window.close()

    # Crée une instance de la class RandomAnimationGenerator nommée tool_window
    tool_window = ui.RandomAnimationGenerator()

    # Utilise ui.py pour créer le ui
    tool_window.build_ui()

    # Connecte le generate button à ma fonction on_generate ici
    tool_window.generate.clicked.connect(on_generate)

    # Ouvre la fenêtre maintenant que tout est initié
    tool_window.show()

main()
# correction