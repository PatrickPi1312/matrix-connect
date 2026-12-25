from PIL import Image, ImageDraw
def bez(p0,p1,p2,p3,n=40):
    return [tuple((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t**2*c+t**3*d for a,b,c,d in zip(p0,p1,p2,p3)) for t in [i/n for i in range(1,n+1)]]
P1=[(35,0),(305,0),(270,42),(184,42),(184,110),(154,132),(127,110),(127,42),(0,42)]
P2=[(25,62)]+bez((25,62),(48,62),(68,80),(94,99))+[(151,142),(122,165),(73,128),(73,235),(25,235)]
P3=[(304,51),(304,235),(256,235),(256,128),(151,207),(124,185),(266,76)]+bez((266,76),(282,63),(292,55),(304,51))
GRUEN=(0,136,88,255)
def zeichen(groesse, hinten=(255,255,255,255), farbe=GRUEN, rand=0.16, rund=0.0):
    S=4*groesse; im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
    if hinten: d.rounded_rectangle([0,0,S-1,S-1],radius=int(S*rund),fill=hinten)
    w=S*(1-2*rand); k=w/305; ox=(S-305*k)/2; oy=(S-235*k)/2
    for P in (P1,P2,P3): d.polygon([(ox+x*k,oy+y*k) for x,y in P],fill=farbe)
    return im.resize((groesse,groesse),Image.LANCZOS)
if __name__=='__main__':
    zeichen(1024).save('icon1024.png'); zeichen(1024,rund=0.22).save('icon1024_rund.png')
    zeichen(512,hinten=None,rand=0.05).save('tm_transparent512.png')
    print('ok')
