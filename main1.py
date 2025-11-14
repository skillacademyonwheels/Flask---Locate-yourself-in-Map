# from flask import Flask,request,render_template
# import urllib.request
# import json

# app = Flask(__name__)


# @app.route("/getlocation",methods=["GET","POST"])
# def getmap():
#     if request.method == "POST":
#        location = request.form["location"]
#     else:
#        location = "patna"
    
#     api=""
#     try:
#         source = urllib.request.urlopen("https://nominatim.openstreetmap.org/search?city="+location+"&format=json&addressdetails=1").read()
#         responseData = json.loads(source)
#         result = responseData[0]
#         data = {
#             "address" : str(result.get("address",{})),
#             "state" : str(result.get("state","Unknown")),
#             "country" : str(result.get("country","Unknown"))
#         }

#         return render_template("index.html",data=data)
#     except Exception as e:
#          return render_template("index.html",error=e)




# @app.route("/")
# def hello_world():
#     return render_template("index.html")


# app.run(debug=True)