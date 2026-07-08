import random
hero = 100
villian = 100
while hero > 0 and villian > 0:
    ch = random.choice(["hero", "villian"])
    damage = random.randint(1, 20)
    if ch == "hero":
        hero -= damage
        print("Hero loses", damage, "HP")
    else:
        villian -= damage
        print("Villian loses", damage, "HP")

    print("Hero HP:", hero)
    print("Villian HP:", villian)
    print()
if hero <= 0:
    print("Villian won!")
else:
    print("Hero won!")

