from bubble_studio import sharp_poly_shape,mat_plastic
VIEW='icon'
def build():
    p=[(.18,.95),(-.5,-.1),(-.06,-.1),(-.2,-.95),(.52,.18),(.08,.18),(.42,.95)]
    return [sharp_poly_shape('bolt',p,depth=.1,bevel=.13,mat=mat_plastic('bolt','#FFC21A',rough=.28,coat=.9,grain=0))]
