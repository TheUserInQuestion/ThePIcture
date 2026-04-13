import mpmath
from PIL import Image

def get_grouped_pi(total_digits=60000, group_size=6):
  mpmath.mp.dps = total_digits + 2

  pi_string = str(mpmath.mp.pi).replace('.', '')
  pi_digits = pi_string[:total_digits]
  groups = [pi_digits[i:i+group_size] for i in range(0, len(pi_digits), group_size)]
 
  return groups

pi_groups = get_grouped_pi()

img = Image.new('RGB', (100, 100))
pixels = img.load()

for i, hex_str in emumerate(pi_groups):
  x = i % 100
  y = i // 100

  r = int(hex_str[0:2], 16)
  g = int(hex_str[2:4], 16)
  b = int(hex_str[4:6], 16)

  pixels[x, y] = (r, g, b)

img.show()
img.save("PIcture.png")
