def draw(rank):
    with open("sunflower/data/data.dat", "r") as filein:
        sunflower = filein.read()
    size = 64 + 32 * abs(int(rank))
    sunflower = sunflower.replace("size", str(size))
    if rank < 0:  # flip it
        sunflower = sunflower.replace("/>", ' transform="rotate(180 32 32)"/>')
    return sunflower
