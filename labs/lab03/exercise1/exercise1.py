# Lab 03 Exercise 1: Pixel Brightness Checker
def count_bright_spots (pixel):
    count=0
    for i in range(1,len(pixel)-1):
        if pixel[i+1]< pixel[i] and pixel[i]> pixel [i-1]:
            count +=1
    return count
pixel = [100,120,200,150,180,160,140]
print(count_bright_spots (pixel))
