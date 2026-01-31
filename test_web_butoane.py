from machine import Pin, PWM
from time import sleep
import network
from microdot import Microdot


led_red=PWM(Pin(7, Pin.OUT))
led_blue=PWM(Pin(8, Pin.OUT))
led_yellow=PWM(Pin(9, Pin.OUT))

led_red.freq(10000)
led_blue.freq(10000)
led_yellow.freq(10000)

led_red.duty_u16(0)
led_blue.duty_u16(0)
led_yellow.duty_u16(0)

def conectare_retea(nume, parola):
    ap_if=network.WLAN(network.AP_IF)
    ap_if.active(True)
    ap_if.config(essid=nume, password=parola)
    return ap_if.ifconfig()[0]


pagina="""
    <!doctype html>
    <html>
        <head>
            <title> Titlu </title>
        </head>
        
        <body>
            <h1 align="center"> Pagina de interactiune cu leduri ! </h1>
            <table align="center" height="50%" width="50%">
            <tr>
            <td>
                <form action="/led1" method="get">
                    Valoarea intensitatii ledului rosu :
                    <input type="number" name="val1">
                    <input type="submit" value="Trimite!">
                </form>
            </td>
            </tr>
            <br>
            <tr>
                <td>
                <form action="/led2" method="get">
                    Valoarea intensitatii ledului albastru :
                    <input type="number" name="val2">
                    <input type="submit" value="Trimite!">
                </form>
                 </td>
            </tr>
            <br>
             <tr>
             <td>
                 <form action="/led3" method="get">
                    Valoarea intensitatii ledului galben :
                    <input type="number" name="val3">
                    <input type="submit" value="Trimite!">
                </form>
            </td>
            </tr>
        </table>
        </body>
    </html>
    """

app=Microdot()
ip_meu=conectare_retea("WEB_BUTOANE", "12345678")
print("IP-ul de conectare este ", ip_meu)

@app.route('/')
def index(request):
    led_red.duty_u16(0)
    led_blue.duty_u16(0)
    led_yellow.duty_u16(0)
    return pagina,{'Content-type':'text/html'}

@app.route('/led1')
def index(request):
    try:
        valoare=int(request.args['val1'])
        if valoare>=0 and valoare<=65535:
            led_red.duty_u16(valoare)
        else:
            print("Introduceti valori din intervalul [0, 65535]")
    except ValueError as err:
        print("Introduceti valori din intervalul [0, 65535]")
    return pagina,{'Content-type':'text/html'}

@app.route('/led2')
def index(request):
    try:
        valoare=int(request.args['val2'])
        if valoare>=0 and valoare<=65535:
            led_blue.duty_u16(valoare)
        else:
            print("Introduceti valori din intervalul [0, 65535]")
    except ValueError as err:
        print("Introduceti valori din intervalul [0, 65535]")
    return pagina,{'Content-type':'text/html'}

@app.route('/led3')
def index(request):
    try:
        valoare=int(request.args['val3'])
        if valoare>=0 and valoare<=65535:
            led_yellow.duty_u16(valoare)
        else:
            print("Introduceti valori din intervalul [0, 65535]")
    except ValueError as err:
        print("Introduceti valori din intervalul [0, 65535]")
    return pagina,{'Content-type':'text/html'}
  
    

try:
    app.run(port=80)
except KeyboardInterrupt as err:
    print('Bye bye ')
    app.shutdown()
    


    







