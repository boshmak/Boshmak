def quiet_d(func):
    def wrapper():
    print("соблюдайте тишину")
    result - func()
    print("урок окончен")
    return result
return wrapper
 
@quiet_d
def  lesson():
    print("идет урок")
lesson()