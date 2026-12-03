# -*- coding: utf-8 -*-
"""Liście na strumieniu — alfa 0.1 / WorldViz Vizard 8 / Windows.

Uruchom F5 w Vizardzie. Nie wymaga modeli, tekstur ani bibliotek zewnętrznych.
ENTER: start sesji; SPACJA: liść; P: pauza; R: nowa sesja;
H: napisy; strzałki: rozglądanie; HOME: przywróć widok; ESC: wyjście.

Desktop-first: HardwareRig jest jedynym miejscem konfiguracji sprzętu.
Na później: MODE='VIZCONNECT' + własny plik konfiguracji Quest 3 PC VR.
Konfiguracja nie jest dołączona ani przetestowana; ma ustawić tracking
w początku świata, na pomoście. Przycisk kontrolera należy podłączyć do
experience.release_leaf(). Nie zmieniamy wtedy animacji ani logiki sesji.
Napisy są obiektami świata 3D, a nie przechwyceniem ekranu jednego oka.

Alfa ma oprawę proceduralną, bez nagrania głosu i bez dźwięku.
Nie zapisuje treści myśli ani danych użytkownika. To prototyp ćwiczenia,
nie zwalidowany program profilaktyki nawrotów.

Sprawdzone źródła API:
https://docs.worldviz.com/vizard/latest/commands/viz/startLayer.htm
https://docs.worldviz.com/vizard/latest/commands/viz/vertex.htm
https://docs.worldviz.com/vizard/latest/commands/viz/addText3D.htm
https://docs.worldviz.com/vizard/latest/commands/vizact/onupdate.htm
https://docs.worldviz.com/vizard/latest/vizconnect_tutorial_inputs_navigators.htm
"""
import math
import os
import random
import viz
import vizact

# PARAMETRY: metry, sekundy. Zmiana seed odtwarza inny układ otoczenia.
MODE = 'DESKTOP'
VIZCONNECT_CONFIG = 'vizconnect_quest3.py'
SEED = 2418
SESSION_SECONDS = 300.0
FLOW_SPEED = 0.36                  # m/s, prędkość oddalania się liści
AMBIENT_LEAVES = 16
MAX_USER_LEAVES = 14              # pula, bez tworzenia obiektów co klatkę
RELEASE_COOLDOWN = 1.5
STREAM_WIDTH = 3.8
STREAM_LENGTH = 34.0
EYE_HEIGHT = 1.55


class HardwareRig(object):
    def __init__(self):
        viz.setMultiSample(4)
        self.yaw, self.pitch = 0.0, 16.0
        if MODE == 'DESKTOP':
            viz.setOption('viz.window.width', 1280)
            viz.setOption('viz.window.height', 800)
            viz.go()
            viz.mouse.setOverride(viz.ON)
            self.home()
        elif MODE == 'VIZCONNECT':
            path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                VIZCONNECT_CONFIG)
            if not os.path.isfile(path):
                raise RuntimeError('Brak konfiguracji Quest: ' + path)
            import vizconnect
            vizconnect.go(path)
        else:
            raise ValueError('Nieznany MODE: ' + MODE)

    def home(self):
        if MODE == 'DESKTOP':
            self.yaw, self.pitch = 0.0, 16.0
            viz.MainView.setPosition([0, EYE_HEIGHT, 0])
            viz.MainView.setEuler([self.yaw, self.pitch, 0])

    def update(self, dt):
        if MODE != 'DESKTOP':
            return
        self.yaw += 32 * dt * (int(viz.key.isDown(viz.KEY_RIGHT)) -
                               int(viz.key.isDown(viz.KEY_LEFT)))
        self.pitch += 25 * dt * (int(viz.key.isDown(viz.KEY_DOWN)) -
                                 int(viz.key.isDown(viz.KEY_UP)))
        self.yaw = max(-75, min(75, self.yaw))
        self.pitch = max(-25, min(65, self.pitch))
        viz.MainView.setEuler([self.yaw, self.pitch, 0])


def mesh(triangles, color):
    viz.startLayer(viz.TRIANGLES)
    for tri in triangles:
        for point in tri:
            viz.vertex(point)
    node = viz.endLayer()
    node.color(color)
    node.disable(viz.LIGHTING)
    node.disable(viz.CULL_FACE)
    return node


def quad(a, b, c, d, color):
    return mesh([(a, b, c), (a, c, d)], color)


def box(position, size, color):
    x, y, z = [s * .5 for s in size]
    p = [(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),
         (-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]
    faces = [(0,1,2,3),(4,7,6,5),(0,4,5,1),
             (3,2,6,7),(0,3,7,4),(1,5,6,2)]
    triangles = []
    for a,b,c,d in faces:
        triangles.extend([(p[a],p[b],p[c]), (p[a],p[c],p[d])])
    node = mesh(triangles, color)
    node.setPosition(position)
    return node


def crown(position, radius, height, color):
    triangles = []
    for i in range(9):
        a, b = i * math.tau / 9, (i+1) * math.tau / 9
        triangles.append(((radius*math.cos(a),0,radius*math.sin(a)),
                          (0,height,0),
                          (radius*math.cos(b),0,radius*math.sin(b))))
    node = mesh(triangles, color)
    node.setPosition(position)
    return node


def make_leaf(color):
    # Dwie lekko nachylone połowy dają wyraźny grzbiet liścia.
    outline = [(0,0,-.20),(-.10,0,-.09),(-.12,0,.035),
               (-.075,0,.13),(0,0,.23),(.075,0,.13),
               (.12,0,.035),(.10,0,-.09)]
    triangles = [((0,.018,0), outline[i], outline[(i+1)%8])
                 for i in range(8)]
    node = mesh(triangles, color)
    vein = quad((-.004,.020,-.17),(.004,.020,-.17),
                (.004,.020,.19),(-.004,.020,.19),(.36,.25,.10))
    vein.setParent(node)
    return node


class StreamScene(object):
    def __init__(self):
        rng = random.Random(SEED)
        viz.clearcolor(.69,.80,.81)
        box([0,-.31,14], [90,.3,90], (.29,.39,.29))
        w = STREAM_WIDTH * .5
        quad((-w,-.025,-2),(-w,-.025,STREAM_LENGTH),
             (w,-.025,STREAM_LENGTH),(w,-.025,-2),(.24,.46,.49))
        for side in [-1,1]:
            box([side*(w+.22),-.055,15], [.44,.13,34], (.46,.46,.32))
        # Pomost do początku strumienia, poziom stóp y=0.
        for i in range(12):
            box([0,-.045,-1.5+i*.23], [2.1,.09,.21],
                (.42+(i%3)*.018,.33+(i%3)*.013,.23))
        for side in [-1,1]:
            for i in range(15):
                x = side*rng.uniform(3.3,14)
                z = rng.uniform(3,34)
                h = rng.uniform(3.4,6.5)
                box([x,h*.32,z], [.23,h*.64,.23], (.32,.29,.22))
                for layer in range(3):
                    crown([x,h*.32+layer*h*.16,z],
                          h*(.29-layer*.055),h*.40,
                          (.20+layer*.03,.34+layer*.045,.28+layer*.015))
        self.ripples = []
        for i in range(42):
            length = rng.uniform(.13,.5)
            node = quad((-.012,0,0),(.012,0,0),(.012,0,length),
                        (-.012,0,length),(.37,.58,.59))
            self.ripples.append((node,rng.uniform(-w+.1,w-.1),
                                 rng.uniform(1.2,STREAM_LENGTH),rng.uniform(0,6)))
        self.leaves = []
        for i in range(AMBIENT_LEAVES + MAX_USER_LEAVES):
            user = i >= AMBIENT_LEAVES
            color = (.88,.65,.25) if user else rng.choice([
                (.68,.48,.22),(.58,.61,.30),(.78,.55,.27)])
            node = make_leaf(color)
            node.setScale([1.25,1.25,1.25] if user else [.9,.9,.9])
            item = dict(node=node, user=user, active=not user,
                        x=rng.uniform(-1.2,1.2),z=rng.uniform(2,32),
                        phase=rng.uniform(0,6.28),speed=rng.uniform(.85,1.15))
            node.visible(not user)
            self.leaves.append(item)
        self.time = 0.0
        self.update(0)

    def release(self):
        free = next((v for v in self.leaves if v['user'] and not v['active']),None)
        if free is None:
            return False
        free.update(active=True, x=.10*math.sin(self.time), z=2.05)
        free['node'].visible(True)
        self.update(0)
        return True

    def reset_user_leaves(self):
        for v in self.leaves:
            if v['user']:
                v['active'] = False
                v['node'].visible(False)

    def update(self, dt):
        self.time += dt
        t = self.time
        for node,x,z,phase in self.ripples:
            node.setPosition([x+.025*math.sin(t*.3+phase),-.016,
                              1.2+(z-1.2+t*FLOW_SPEED*.8)%(STREAM_LENGTH-1.2)])
        for v in self.leaves:
            if not v['active']:
                continue
            v['z'] += dt*FLOW_SPEED*v['speed']
            if v['z'] > STREAM_LENGTH:
                if v['user']:
                    v['active'] = False
                    v['node'].visible(False)
                    continue
                v['z'] = 1.3
            p = v['phase']
            drift = .12*math.sin(.31*t+p)+.045*math.sin(.73*t+2*p)
            v['node'].setPosition([v['x']+drift,.012+.004*math.sin(t+p),v['z']])
            v['node'].setEuler([25*math.sin(.21*t+p),
                               2*math.sin(.8*t+p),3*math.sin(.61*t+p)])


class Experience(object):
    def __init__(self, scene):
        self.scene = scene
        self.running, self.paused = False, False
        self.elapsed, self.last_release = 0.0, -100.0
        self.feedback_until = -1.0
        self.show_text = True
        # Stała tablica świata: wspólna dla desktopu i przyszłego stereo.
        self.board = box([0,1.33,4.15],[3.45,.90,.045],(.15,.23,.22))
        self.text = viz.addText3D('')
        self.text.alignment(viz.ALIGN_CENTER_CENTER)
        self.text.setPosition([0,1.38,4.10])
        self.text.setScale([.087,.087,.087])
        self.text.color(.95,.94,.83)
        self.text.disable(viz.LIGHTING)
        self.hint = viz.addText3D('ENTER: start   SPACJA: liść   P: pauza\nH: napisy   R: od nowa   strzałki: widok')
        self.hint.alignment(viz.ALIGN_CENTER_CENTER)
        self.hint.setPosition([0,1.01,4.10])
        self.hint.setScale([.048,.048,.048])
        self.hint.color(.77,.83,.76)
        self.hint.disable(viz.LIGHTING)
        self.last_message = None
        self.refresh()

    def start(self):
        if not self.running:
            self.running, self.paused = True, False
            self.elapsed, self.last_release = 0.0, -100.0
            self.scene.reset_user_leaves()
            self.refresh()

    def reset(self):
        self.running, self.paused = False, False
        self.elapsed = 0.0
        self.feedback_until = -1.0
        self.scene.reset_user_leaves()
        self.refresh()

    def release_leaf(self):
        if not self.running or self.paused or self.elapsed >= SESSION_SECONDS:
            return
        if self.elapsed-self.last_release < RELEASE_COOLDOWN:
            return
        if self.scene.release():
            self.last_release = self.elapsed
            self.feedback_until = self.elapsed+3

    def pause(self):
        if self.running and self.elapsed < SESSION_SECONDS:
            self.paused = not self.paused
            self.refresh()

    def toggle_text(self):
        self.show_text = not self.show_text
        for node in [self.board,self.text,self.hint]:
            node.visible(self.show_text)

    def refresh(self):
        f = self.elapsed / max(1,SESSION_SECONDS)
        if not self.running:
            message = 'Liście na strumieniu\nUsiądź wygodnie. To chwila na obserwację.\nNaciśnij ENTER, gdy chcesz zacząć.'
        elif self.paused:
            message = 'Pauza\nMożesz przerwać w dowolnym momencie.\nP — wróć do ćwiczenia.'
        elif f >= 1:
            message = 'Na dziś wystarczy.\nZauważ otoczenie i kontakt stóp z podłożem.\nCo zabierzesz z tej chwili do swojego dnia?'
        elif self.elapsed < self.feedback_until:
            message = 'Możesz powierzyć tę myśl liściowi.\nObserwuj przez chwilę, jak płynie.\nNie musisz sprawdzać, czy myśl zniknęła.'
        elif f < .10:
            message = 'Zauważ wodę, kolory i płynące liście.\nOddychaj tak, jak jest Ci wygodnie.\nNie musisz niczego zmieniać.'
        elif f < .24:
            message = 'Gdy zauważysz myśl, możesz wyobrazić ją na liściu.\nSPACJA wypuszcza liść na wodę.\nNie wpisuj myśli — wystarczy ją zauważyć.'
        elif f < .46:
            message = 'Pozwól liściowi płynąć we własnym tempie.\nJeśli myśl wraca, to w porządku.\nMożesz zauważyć ją jeszcze raz.'
        elif f < .72:
            message = 'Kiedy pochłonie Cię jakaś historia,\nłagodnie wróć do widoku strumienia.\nNie trzeba zatrzymywać myśli.'
        elif f < .92:
            message = 'Możesz wypuścić kolejny liść albo tylko patrzeć.\nNie ma właściwej liczby liści.\nSpokój nie jest warunkiem ukończenia.'
        else:
            message = 'Za chwilę zakończymy.\nZauważ także dźwięki w swoim pokoju.\nMożesz wracać do zauważania myśli bez gogli.'
        if message != self.last_message:
            self.text.message(message)
            self.last_message = message

    def update(self, dt):
        if not self.paused:
            self.scene.update(dt)
            if self.running:
                self.elapsed = min(SESSION_SECONDS,self.elapsed+dt)
        self.refresh()


rig = HardwareRig()
scene = StreamScene()
experience = Experience(scene)

vizact.onkeydown(viz.KEY_RETURN, experience.start)
vizact.onkeydown(' ', experience.release_leaf)
vizact.onkeydown('p', experience.pause)
vizact.onkeydown('r', experience.reset)
vizact.onkeydown('h', experience.toggle_text)
vizact.onkeydown(viz.KEY_HOME, rig.home)


def update():
    # Ograniczenie dt zapobiega skokom po zatrzymaniu debuggera/okna.
    dt = min(max(viz.getFrameElapsed(),0.0),.1)
    rig.update(dt)
    experience.update(dt)


vizact.onupdate(0,update)
print('Liście na strumieniu | alfa 0.1 | ' + MODE)
print('ENTER start | SPACJA liść | P pauza | R reset | H napisy | HOME widok')
