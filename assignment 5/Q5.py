def fun1():
    fruits = {"Apple","Banana","Orange"}

    print(f"set of fruits:{fruits}")


    fruits.add("Coconut")
    print(f"After Adding Coconut")
    print(f"fruits:{fruits}")

    fruits.add("Kiwi")
    print(f"After Adding Kiwi")
    print(f"fruits:{fruits}")

    fruits.add("Mango")
    print(f"After Adding Mango")
    print(f"fruits:{fruits}")

    fruits.remove("Kiwi")
    print(f"fruits after remove:{fruits}")

    fruits.remove("Coconut")
    print(f"fruits after removing:{fruits}")
fun1()
