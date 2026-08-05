import os


class ProjectExplorer:

    def __init__(self, root_folder):
        self.root_folder = root_folder

    def get_project_structure(self):

        project = {}

        for root, dirs, files in os.walk(self.root_folder):

            relative = os.path.relpath(root, self.root_folder)

            project[relative] = files

        return project