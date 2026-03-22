import pygame, random, math, time
pygame.init()
W,H = 1000,700
s = pygame.display.set_mode((W,H))
clk = pygame.time.Clock()
t0 = time.time()
B = (0,0,0)
G = (0,255,0)
WHT = (255,255,255)
chars = list("VECTOR")
pts = []
for i in range(720):
    u = random.uniform(-1,1)
    a = random.uniform(0,math.tau)
    r = 260 * math.sqrt(1-u*u)
    x = r*math.cos(a)
    y = r*math.sin(a)
    z = 260*u
    pts.append([x,y,z,random.choice(chars), random.random()*6.28, random.random()])
    energy = 0
    while True:
        dt = clk.tick(60)/1000
        t = time.time()-t0
        if t > 15:pygame.quit();exit()
        for e in pygame.event.get():
            if e.type == pygame.QUIT:pygame.quit();exit()
        s.fill(B)
        phase = int(t//3)
        energy += dt*(2+phase*2.4)
        rot = t*0.7
        tilt = math.sin(t*0.9)*0.6
        cx = W/2
        cy = H/2
        for p in pts:
            x,y,z,ch,a,seed=p
            r = math.sqrt(x*x+y*y+z*z)+0.0001
            nx,ny,nz = x/r, y/r, z/r
            if phase == 0:
                wave = math.sin(energy+a)*120
                x += nx*wave*dt
                y += ny*wave*dt
                z += nz*wave*dt
            elif phase == 1:
                hel = math.atan2(y,x)+dt*3.8
                dist = math.sqrt(x*x+y*y)
                x = math.cos(hel)*dist
                y = math.sin(hel)*dist
                z += math.sin(energy+seed*4)*200*dt
            elif phase == 2:
                x += math.sin(energy*2+a)*260*dt
                y += math.cos(energy*2+a)*260*dt
                z += math.sin(energy*1.6+seed)*260*dt
            elif phase == 3:
                x -= nx*420*dt
                y -= ny*420*dt
                z -= nz*420*dt
            else:
                x += nx*math.cos(energy*2.5+seed)*340*dt
                y += ny*math.cos(energy*2.5+seed)*340*dt
                z += nz*math.cos(energy*2.5+seed)*340*dt
            p[0],p[1],p[2] = x,y,z
            xr = x*math.cos(rot)-z*math.sin(rot)
            zr = x*math.sin(rot)+z*math.cos(rot)
            yr = y*math.cos(tilt)-zr*math.sin(tilt)
            zr = y*math.sin(tilt)+zr*math.cos(tilt)
            f=950/(zr+950)
            sx = cx + xr*f
            sy = cy + yr*f
            size = max(1,4*f)
            col = G if random.random()>0.02 else WHT
            if random.random()<0.08:
                surf=pygame.font.SysFont("Consolas", int(16+10*f),bold=True).render(ch,True,col)
                s.blit(surf,(sx-size,sy-size))
            else:
                s.fill(col,(int(sx),int(sy),int(size),int(size)))
        pygame.display.flip()