import ipywidgets

def func_1(x: int) -> int:
    return x


ipywidgets.interact(func_1, x = 10)
ipywidgets.interact(func_1, x = True)
ipywidgets.interact(func_1, x = "mn")
ipywidgets.interact(func_1, x = ["sm","mn","cd"])
ipywidgets.interact(func_1, x = {"sm":0,"mn":1,"cd":2})

ipywidgets.interact(func_1, x = ipywidgets.fixed("mn"))

ipywidgets.interact(func_1, x = (-50,50,5))

@ipywidgets.interact(x=5, y=True)
def func_2(x,y):
    return(x,y)


# from Ipython.display import display

