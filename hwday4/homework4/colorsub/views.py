from django.shortcuts import render

def colorsub(request):
    if request.method == "POST":
        name = request.POST.get("name")
        color = request.POST.get("color")

        return render(request, "formdata.html", {
            "name": name,
            "color": color,
            "full_data": request.POST
        })

    return render(request, "index.html")
