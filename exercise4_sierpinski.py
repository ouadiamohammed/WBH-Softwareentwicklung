#!/usr/bin/env python3


"""
exercise4_sierpinski

Generate the Sierpinski triangle using a recursive subdivision algorithm.
"""



import argparse
from PIL import Image, ImageDraw

COLOR = 'black'
IMG_SIZE = 800

class Triangle():
    """
    Lightweight container for a triangle defined by three 2D integer vortex coordinates.

    Atributes
    ---------
    p1, p2, p3 : tuple[int, int]
        Vortex coordinates in picel space (x, y).
    """
    def __init__(self, p1: tuple[int, int], p2: tuple[int, int], p3: tuple[int, int]) -> None:
        self.p1: tuple[int, int]= p1
        self.p2: tuple[int, int]= p2
        self.p3: tuple[int, int]= p3
    
    def __iter__(self) -> iter:
        return iter((self.p1, self.p2, self.p3))

def draw_triangle(draw: ImageDraw.Draw, triangle: Triangle) -> None:
    """
    Draw the three edges of triangle onto a PIL ImageDraw object.

    Parameters
    ----------    
    draw: ImageDraw.Draw
        PIL drawing context obtained vie ImageDraw.Draw(image).
    triangle: Triangle
        Triangle instance whose edges will be drawn.
    
    Returns
    -------
    None
    """
    (a, b ,c) = triangle
    draw.line([a, b], fill=COLOR)
    draw.line([b, c], fill=COLOR)
    draw.line([c, a], fill=COLOR)

def midpoint(p1: tuple[int, int], p2: tuple[int, int]) -> tuple[int, int]:
    """
    Compute the midpoint between two pixel coordinates.
    

    Parameters
    ----------
    p1, p2: tuple[int, int]
        Input pixel coordinates (x, y).
    :param p2: Description

    Returns
    -------
    tuple[int, int]
        The midpoint coordinate using integer division.
    """
    return ((p1[0] + p2[0]) // 2, (p1[1] + p2[1]) // 2)

def draw_sierpinski(draw: ImageDraw.Draw, triangle: Triangle, depth: int = 1) -> None:
    """
    Recursive draw the Sierpinski triangle by subdividing trinagle.

    Parameters
    ----------
    draw: ImageDraw.Draw
        PIL drawing context.
    triangle: Triangle
        Triangle to subdivide and draw.
    depth: int, optional
        Recursion depth (non-negative). Default is 1.
    """
    if depth < 0:
        raise ValueError('ARGS Error: Depth must be non-negative')
    if depth == 0:
        return
    draw_triangle(draw, triangle)
    (a, b, c) = triangle
    ab_mid: tuple[int, int]= midpoint(a, b)
    ac_mid: tuple[int, int]= midpoint(a, c)
    bc_mid: tuple[int, int]= midpoint(b, c)
    draw_sierpinski(draw=draw, triangle=Triangle(a, ab_mid, ac_mid), depth=depth - 1)
    draw_sierpinski(draw=draw, triangle=Triangle(b, ab_mid, bc_mid), depth=depth - 1)
    draw_sierpinski(draw=draw, triangle=Triangle(c, ac_mid, bc_mid), depth=depth - 1)

def main() -> int:
    
    parser: argparse.ArgumentParser= argparse.ArgumentParser(description='Draww Sierpinski Triangle')
    parser.add_argument('-d', '--depth', type=int, help='Depth of the Seirpinski Triangle')
    parser.add_argument('-o', '--output', type=str, help='Output PNG file (default: sierpinski.png)', default='sierpinski.png')
    args: argparse.Namespace= parser.parse_args()

    img = Image.new('RGB', (IMG_SIZE, IMG_SIZE), 'white')
    draw = ImageDraw.Draw(img)
    
    triangle = Triangle(
                (0, IMG_SIZE - 1),
                (IMG_SIZE - 1, IMG_SIZE - 1),
                (IMG_SIZE // 2, 0)
            )
    
    depth = int(args.depth if args.depth is not None else 1)
    
    try:
        draw_sierpinski(draw= draw, triangle= triangle, depth=depth)
        img.save(args.output)
    except ValueError as err:
        print(err)
        return 1
    return 0


if __name__ == '__main__':
    main()

