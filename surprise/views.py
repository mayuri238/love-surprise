from django.shortcuts import render, redirect

SECRET_PASSWORD = "Bebu"
HINT = "It’s something you calls me🤍"


def home(request):
    if 'tries' not in request.session:
        request.session['tries'] = 0

    error = ""
    hint = ""
    lockout = False

    if request.method == "POST":
        name = request.POST.get("name")
        password = request.POST.get("password")

        if password == SECRET_PASSWORD:
            request.session['unlocked'] = True
            request.session['name'] = name
            request.session['tries'] = 0
            return redirect('/valentine/')


        else:
            request.session['tries'] += 1
            tries = request.session['tries']

            if tries == 1:
                hint = HINT
                error = "Not quite… try again 💭"

            elif tries >= 3:
                lockout = True
                error = "Too many tries 😌 But I still love you."

            else:
                error = "Hmm… think again 💌"

    return render(request, "home.html", {
        "error": error,
        "hint": hint,
        "lockout": lockout
    })


def surprise(request):
    if not request.session.get('unlocked'):
        return redirect('/')

    name = request.session.get('name', 'Love')

    return render(request, "surprise.html", {
        "name": name,
        "welcome_msg": "I love you so much ❤️"
    })
def valentine(request):
    if not request.session.get('unlocked'):
        return redirect('/')
    return render(request, 'valentine.html')


def memory_ride(request):
    if not request.session.get('unlocked'):
        return redirect('/')
    return render(request, 'memory_ride.html')
