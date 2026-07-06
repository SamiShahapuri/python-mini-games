import qrcode as qr


# link = input("Enter the URL: ")
# img = qr.make(link)
# if "www." in link:
#     a,b = link.split("www.")     # mere bete
#     x,y = b.split(".")           # name = link.split("www.")[1].split(".")[0]
#     img.save(f"{x}.png")
# else:
#     print("Enter valid url")
    
img = qr.make("ruturaaj ki gaand maaro")
img.save("rutu.png")


