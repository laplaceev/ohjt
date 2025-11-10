from urllib import request
import toml
from project import Project


class ProjectReader:
    def __init__(self, url):
        self._url = url

    def get_project(self):
        # tiedoston merkkijonomuotoinen sisältö
        content = request.urlopen(self._url).read().decode("utf-8")
        
        # deserialisoi TOML-merkkijono
        data = toml.loads(content)
        
        # poimi poetry-metatiedot (usein pyproject.toml käyttää tool.poetry -rakennetta)
        poetry = data.get("tool", {}).get("poetry", {})

        name = poetry.get("name")
        description = poetry.get("description")
        license = poetry.get("license")
        authors = poetry.get("authors", [])

        # riippuvuudet ja dev-riippuvuudet avaimina
        dependencies = list(poetry.get("dependencies", {}).keys())
        dev_dependencies = list(poetry.get("dev.dependencies", {}).keys())

        return Project(name, description, dependencies, dev_dependencies, license, authors)
