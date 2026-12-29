def fun():
    list = [11,22,33,44,55]
    print(f"List ={list}")
    print("_" * 80)
    list.clear()
    print("List after clear() = {list}")
    print("_" * 80)
    print("Delete the list using del:")
    del list

fun()