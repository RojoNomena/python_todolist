# Importation du module json pour sauvegarder les tâches dans un fichier
import json
import os  # Module pour les opérations sur les fichiers


class ToDoList:
    """
    Classe principale de l'application To-Do List
    Gère l'ajout, la suppression, l'affichage et la sauvegarde des tâches
    """

    def __init__(self, filename="todolist.json"):
        """
        Initialise la liste de tâches et charge les données depuis un fichier
        :param filename: nom du fichier de sauvegarde (par défaut: todolist.json)
        """
        self.filename = filename
        self.tasks = []
        self.load_tasks()  # Charge les tâches existantes au démarrage

    def load_tasks(self):
        """
        Charge les tâches depuis le fichier JSON
        Si le fichier n'existe pas, initialise une liste vide
        """
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                try:
                    self.tasks = json.load(f)
                except json.JSONDecodeError:
                    self.tasks = []
        else:
            self.tasks = []

    def save_tasks(self):
        """
        Sauvegarde les tâches dans le fichier JSON
        """
        with open(self.filename, 'w') as f:
            json.dump(self.tasks, f, indent=4)

    def add_task(self, description):
        """
        Ajoute une nouvelle tâche à la liste
        :param description: description de la tâche à ajouter
        """
        task = {
            "id": len(self.tasks) + 1,
            "description": description,
            "completed": False
        }
        self.tasks.append(task)
        self.save_tasks()
        print(f"Tâche ajoutée: {description}")

    def complete_task(self, task_id):
        """
        Marque une tâche comme complétée
        :param task_id: ID de la tâche à compléter
        """
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = True
                self.save_tasks()
                print(f"Tâche {task_id} marquée comme complétée.")
                return
        print(f"Tâche {task_id} non trouvée.")

    def delete_task(self, task_id):
        """
        Supprime une tâche de la liste
        :param task_id: ID de la tâche à supprimer
        """
        self.tasks = [task for task in self.tasks if task["id"] != task_id]
        # Réattribue les IDs pour maintenir la séquence
        for idx, task in enumerate(self.tasks, start=1):
            task["id"] = idx
        self.save_tasks()
        print(f"Tâche {task_id} supprimée.")

    def show_tasks(self):
        """
        Affiche toutes les tâches avec leur statut
        """
        if not self.tasks:
            print("Aucune tâche dans la liste.")
            return

        print("\nListe des tâches:")
        for task in self.tasks:
            status = "✓" if task["completed"] else " "
            print(f"{task['id']}. [{status}] {task['description']}")
        print()


def display_menu():
    """
    Affiche le menu principal de l'application
    """
    print("\nMenu To-Do List:")
    print("1. Afficher les tâches")
    print("2. Ajouter une tâche")
    print("3. Compléter une tâche")
    print("4. Supprimer une tâche")
    print("5. Quitter")


def main():
    """
    Fonction principale qui gère l'interaction avec l'utilisateur
    """
    todo_list = ToDoList()

    while True:
        display_menu()
        choice = input("Choisissez une option (1-5): ")

        if choice == "1":
            todo_list.show_tasks()
        elif choice == "2":
            description = input("Entrez la description de la tâche: ")
            todo_list.add_task(description)
        elif choice == "3":
            todo_list.show_tasks()
            try:
                task_id = int(input("Entrez l'ID de la tâche à compléter: "))
                todo_list.complete_task(task_id)
            except ValueError:
                print("Veuillez entrer un ID valide.")
        elif choice == "4":
            todo_list.show_tasks()
            try:
                task_id = int(input("Entrez l'ID de la tâche à supprimer: "))
                todo_list.delete_task(task_id)
            except ValueError:
                print("Veuillez entrer un ID valide.")
        elif choice == "5":
            print("Merci d'avoir utilisé la To-Do List. Au revoir!")
            break
        else:
            print("Option invalide. Veuillez choisir un nombre entre 1 et 5.")


if __name__ == "__main__":
    main()