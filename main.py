from typing import List, Dict

class TreeStore:
    def __init__(self, items: List[Dict[str,str]]) -> None:
        self._items = items

        # Для ускорения лучше один раз посторить хэш-таблицы 
        # и снизить временную сложность до O(1)
        self._items_by_id = {}
        self._children_by_parent = {}

        # Дополнительный кэш для метода getAllParrents, чтобы уменьшить время для ранее
        # запрошенных веток до O(1), для первого запроса дочернего элемента будет O(n)
        self._parent_branches = {}
        
        # Заполнение таблиц
        for item in items:
            item_id = item["id"]
            parent_id = item["parent"]

            self._items_by_id[item_id] = item

            if parent_id not in self._children_by_parent:
                self._children_by_parent[parent_id] = []
            
            self._children_by_parent[parent_id].append(item)
    
    def getAll(self)->List[Dict[str,str]]:
        """
        Возвращает исходную структуру
        :return: List[Dict[str,str]] 
        """
        return self._items
    
    def getItem(self, id: int)-> Dict[str,str]:
        """
        Возвращает объект по идентификатору из исходной структуры
        :param id: Идентификатор объекта
        :return: Dict[str,str]
        """
        return self._items_by_id.get(id)
    
    def getChildren(self, id: int)-> List[Dict[str,str] | None]:
        """
        Возвращает массив объектов являющихся дочернеми для целевого или пустой массив
        :param id: Идентификатор целевого объекта
        :return: List[Dict[str,srt] | None ]
        """
        return self._children_by_parent.get(id, [])
    
    def getAllParents(self, id: int)-> List[Dict[str,str]]:
        """
        Возвращает ветку от целевого элемента до корня
        :param id: Идентификатор целевого элемента
        :return: List[Dict[str,str]]
        """

        # Проверка кэша
        if id in self._parent_branches:
            return self._parent_branches[id]
        
        result = []
        current = self.getItem(id)

        if not current:
            self._parent_branches[id] = []
            return []

        parent_id = current["parent"]

        while parent_id != "root":
            parent_item = self.getItem(parent_id)

            if not parent_item:
                break

            result.append(parent_item)
            parent_id = parent_item["parent"]
        
        # Загоняем в кэш
        self._parent_branches[id] = result

        return result


items = [
    {"id": 1, "parent": "root"},
    {"id": 2, "parent": 1, "type": "test"},
    {"id": 3, "parent": 1, "type": "test"},
    {"id": 4, "parent": 2, "type": "test"},
    {"id": 5, "parent": 2, "type": "test"},
    {"id": 6, "parent": 2, "type": "test"},
    {"id": 7, "parent": 4, "type": None},
    {"id": 8, "parent": 4, "type": None}
]

ts = TreeStore(items)

print("getAll():", ts.getAll())
print("getItem(7):", ts.getItem(7))
print("getChildren(4):", ts.getChildren(4))
print("getChildren(5):", ts.getChildren(5))
print("getAllParents(7):", ts.getAllParents(7))
    