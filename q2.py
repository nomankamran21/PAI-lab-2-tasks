products={
    1:{"name":"laptop","price":100000,"quantity":10 ,"category":"electronics"},
    2:{"name":"mouse","price":2000,"quantity":20,"category":"accessories"},
    3:{"name":"keyboard","price":3000,"quantity":30,"category":"accessories"},
    4:{"name":"monitor","price":4000,"quantity":40,"category":"electronics"},
    5:{"name":"headphone","price":5000,"quantity":50,"category":"accessories"},
    6:{"name":"speaker","price":6000,"quantity":60,"category":"electronics"},
    7:{"name":"camera","price":7000,"quantity":70,"category":"electronics"},
    8:{"name":"microphone","price":8000,"quantity":80,"category":"accessories"},
    9:{"name":"printer","price":9000,"quantity":90,"category":"electronics"},
    10:{"name":"scanner","price":10000,"quantity":100,"category":"electronics"},
}

def lookup(id):
    if id in products:
        return products[id]
    else:
        return "Product not found"


def updateprice(id,price):
    if id in products:
        products[id]["price"]=price
        return "Price updated successfully"
    else:
        return "Product not found"

    
     
def stockupdate(id,quantity):
    if id in products:
        products[id]["quantity"]=quantity
        return "Stock updated successfully"
    else:
        return "Product not found"

def checkavb():
    for id in products:
        if products[id]["quantity"]==0:
            print("Product",products[id]["name"],"is out of stock")
        else:
            print("Product",products[id]["name"],"is in stock")            
        
        
        
print(lookup(1))
updateprice(1,1000)
stockupdate(1,100)
checkavb()