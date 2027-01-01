"""W09. Execute after joinpage.py inside alcoves.py, using its drawing helpers."""


def pillar_page():
    import sightlines as sl
    frame, frame_edge = '#98d9ca', '#146b66'
    ret, ret_edge = '#F7D7A1', '#975814'
    flat, edge = '#c5deef', '#285a81'
    skin, wedge, border = '#844325', '#c4a5ee', '#693b9f'

    header(9, 'Pillar joints   /   Square ends on the angled flats',
           'Plan projection. The audience is below. Darker strips show the posts at the blocks. Keep both W11 ends square. Lay the triangular blocks flat.',
           'W11 shown    /    Mirror for W5    /    Stock on B03')
    label(36, 652, 'Inner end   /   W10 and W11', 15.5, ink, 'b')
    label(619, 652, 'Outer end   /   W11 and W12', 15.5, ink, 'b')
    for x, fill, txt in [(383, frame, 'Pillar front'), (489, ret, 'Return'),
                         (950, skin, '1/8″ skin'), (1040, wedge, '2×4 block')]:
        swatch(x, 653, fill, txt)
    line(603, 338, 603, 667, rule, .85)
    line(36, 328, 1188, 328, rule, .9)

    # Coordinates in the model's plan. X increases to house right, Z downstage.
    co, si = math.cos(math.pi / 6), math.sin(math.pi / 6)
    fit, depth, sheet = 64.125, 3.625, .125
    x0, z0 = 131.75, -156.4375
    def wall(t, d=0):
        return x0 + t*co + d*si, z0 + t*si - d*co

    A, B = wall(0), wall(0, depth)
    D, E = wall(fit), wall(fit, depth)
    C, F = (A[0], B[1]), (E[0], D[1])
    # The outer skin stops at the bevel. The bare frame extends to the block.
    face_run = fit - sl.trim
    assert abs(wall(face_run,sheet)[0]-185.375)<1e-7
    assert abs(wall(face_run)[0]-185.3125)<1e-7
    for dx, reach in zip((.125,.875),sl.edge[1:3]):
        t=(185.25+dx-x0-sheet*si)/co
        assert abs(wall(t,sheet)[1]+122.375+reach)<1e-7
    assert abs(A[0] - (123.75+8)) < 1e-7 and D[1] == -124.375
    assert abs(math.dist(A, B)-depth) < 1e-7
    assert 185.25 < D[0] < E[0] < 189.25
    assert -157.855 < A[1] < -156.355 and B[1] < -157.855
    def inch(v):
        return number(v) + '″'
    def dotted(x, y, u, v, col=steel):
        line(x,y,u,v,col,.95,[1.5,2.3])
    def dim(x, end, y, ref, caption):
        for xx in (x,end):
            dotted(xx,ref,xx,y+math.copysign(4,y-ref))
        dimension(x,end,y,caption,size=11.3)
    def vdim(a, b, x, ref, caption):
        for y in (a,b):
            dotted(ref,y,x+math.copysign(4,x-ref),y)
        dimension(a,b,x,caption,True,11.2)
    def lead(p, x, y, title, detail, col):
        u, v = p
        line(u,v,x-12,y-3,col,.9)
        line(x-12,y-3,x-4,y-3,col,.9)
        rect(u-1.9,v-1.9,3.8,3.8,col)
        label(x,y,title,11.6,col,'b')
        label(x,y-16,detail,10.8,steel)

    # The pale area is a projection of the whole frame. Darker strips show
    # the actual end stiles, which are perpendicular to the flat's face.
    k = 21
    def draw_wall(P, start, end, inner):
        def strip(a, b, near, far, color, outline):
            poly([P(*wall(t,d)) for t,d in ((a,near),(b,near),(b,far),(a,far))],
                 color,outline,.9)
        strip(start,end,sheet,depth,flat,edge)
        strip(start,min(end,face_run),0,sheet,skin,skin)
        t = start if inner else end-.75
        strip(t,t+.75,sheet,depth,'#87badb',edge)
        x,y = P(*wall((start+end)/2,1.85))
        label(x,y-3,'W11   /   30°',12,ink,'b','c',-30)
        # A short break mark at the cropped end.
        t = end if inner else start
        for u in (-.12,.12):
            line(*P(*wall(t+u-.23,-.12)),*P(*wall(t+u+.23,depth+.12)),white,2.3)
    def draw_piece(P, x1,z1,x2,z2,color,outline):
        left, low = P(x1,z1)
        right, high = P(x2,z2)
        assert high>low and right>left
        rect(left,low,right-left,high-low,color,outline,.9)

    def inner(x,z):
        return 304+k*(x-A[0]), 451-k*(z-A[1])
    def outer(x,z):
        return 850+k*(x-D[0]), 433-k*(z-D[1])
    # W10's return meets bare W9. W9's face skin starts at the heel of
    # the return, so the ⅛″ skin does not sit between the two frames.
    def part(*args):
        draw_piece(inner,*args)
    part(123.875,-156.375,131.75,-159.875,frame,frame_edge)
    part(123.75,-156.25,131.75,-156.375,skin,skin)
    part(123.75,-156.375,123.875,-164.25,skin,skin)
    part(123.875,-159.875,126.125,-164.25,ret,ret_edge)
    # The shared upright backs the front and the side. The other
    # front upright is the seat for the inner triangular blocks.
    for x in (123.875,131):
        part(x,-156.375,x+.75,-159.875,'#63bfa9',frame_edge)
    part(123.875,-163.5,126.125,-164.25,'#e9b668',ret_edge)
    part(126,-164.25,126.125,-165.25,skin,skin)
    part(126.125,-159.875,129.625,-165.25,mist,steel)
    part(126.125,-159.875,129.625,-160.625,'#87badb',edge)
    draw_wall(inner,0,9.2,True)
    poly([inner(*p) for p in (A,B,C)],wedge,border,1.3)
    label(219,459,'W10   /   Front',12.3,ink,'b','c')
    label(157,556,'Return',11.5,ink,'b','c',90)
    label(174,556,'2¼″',11.5,ret_edge,'b','c',90)
    label(221,560,'W9',12,steel,'b','c')


    for u in (-.12,.12):
        line(*inner(125.86,-164.75+u-.2),*inner(129.76,-164.75+u+.2),white,2.5)
    dim(136,304,413,444,'8″ face')
    vdim(inner(0,-156.25)[1],inner(0,-164.25)[1],72,134,'8″ overall')
    vdim(inner(0,-159.875)[1],inner(0,-164.25)[1],108,134,'4⅜″')
    lead(inner(126.0625,-164.25),373,619,'W9 skin stops here','4⅜″ from the end of the flat.',skin)
    lead(inner(132.38,-158.91),373,573,'Inner block','Long leg meets the W10 frame.',border)
    lead(inner(*wall(.375,1.7)),400,505,'Square end stile','3 1/2″ frame + 1/8″ skin',edge)
    label(45,371,'Fit the 2¼″ return tight to bare W9. Mirror this joint at W6 and W7.',11.2,ink,'b')
    label(45,351,'The left post is shared. The right post takes the blocks. See W12 for the 96″ seam.',11,steel)

    # W12 has a 2″ front rip and 1 1/2″ setback rip. The outer block
    # bears on the 2″ post. The corner post also supports the 2″ reveal.
    def step(*args):
        draw_piece(outer,*args)
    step(186.125,-122.375,192.375,-124.375,frame,frame_edge)
    for a,b,t,u,fill,edge1 in [(0,.125,*sl.skin_edge,skin,skin),(.125,.875,*sl.edge[1:3],frame,frame_edge)]:
        poly([outer(185.25+x,-122.375-d) for x,d in [(a,0),(b,0),(b,u),(a,t)]],fill,edge1,.85)
    step(187.875,-122.375,188.625,-124.375,'#63bfa9',frame_edge)
    step(192.375,-122.375,193.125,-125.875,'#63bfa9',frame_edge)
    step(185.25,-122.25,193.25,-122.375,skin,skin)
    step(193.125,-122.375,193.25,-124.25,skin,skin)
    step(193.25,-124.25,198.75,-124.375,skin,skin)
    step(193.125,-124.375,198.75,-125.875,ret,ret_edge)
    step(198,-124.375,198.75,-125.875,'#e9b668',ret_edge)
    step(198.75,-124.375,202.375,-125.875,'#fdf1dd',ret_edge)
    draw_wall(outer,fit-9.8,fit,False)
    poly([outer(*p) for p in (D,E,F)],wedge,border,1.3)
    label(918,407,'W12',12.2,ink,'b','c')
    label(1024,445,'Setback',11.4,ink,'b','c')
    dim(outer(185.25,0)[0],outer(193.25,0)[0],357,385,'8″ face')
    dim(outer(193.25,0)[0],outer(198.75,0)[0],357,385,'5 1/2″ exposed')
    u,v=outer(*wall(face_run,sheet))
    label(632,455,'Stop W11 skin',11.6,skin,'b')
    label(632,439,'Scribe to W12R',10.8,steel)
    line(714,451,u,v,skin,.9)
    rect(u-1.9,v-1.9,3.8,3.8,skin)
    lead(outer(E[0]-.38,D[1]-.82),931,563,'Outer block','Bears on the 2″ deep upright.',border)
    lead(outer(192.75,-124.95),1008,507,'Shared 1×4 upright','Front, reveal and setback.',frame_edge)
    label(619,376,'See W13.',11.3,ink,'b')
    label(619,357,'Check 9 1/2″ against',11,steel)
    label(619,342,'the 9 1/4″ drawing.',11,steel)

    label(36,300,'Block pattern   /   Top view',15,ink,'b')
    long_leg, short_leg = depth*co, depth*si
    x,y,s = 90,128,63
    u,v = x+long_leg*s,y+short_leg*s
    poly([(x,y),(u,y),(u,v)],wedge,border,1.35)
    line(u-10,y,u-10,y+10,border,1)
    line(u-10,y+10,u,y+10,border,1)
    dim(x,u,y-20,y-3,'about '+inch(long_leg))
    vdim(y,v,u+28,u+2,inch(short_leg))
    label(x+72,y+9,'30°',11,border,'b','c')
    label((x+u)/2-6,(y+v)/2+10,inch(depth)+' block edge',11.5,border,'b','c',30)
    label(36,267,'Cut from a 2×4 laid flat. Each block is 1 1/2″ high.',11.3,steel)
    label(36,85,'Use the 30° angle and 3 5/8″ edge for the pattern.',11.2,ink,'b')
    label(36,67,'The long leg is rounded to the nearest 1/16″.',11.1,steel)
    line(374,60,374,310,rule,.8)

    label(395,300,'Bare frame lengths   /   W5 and W11',15,ink,'b')
    table(395,282,380,[9,83,194,298],
          ['FLAT','AS DRAWN','FRAME','VS PLAN*'],
          [['W5','69 1/4″',inch(fit),inch(69.25-fit)],
           ['W11','69″',inch(fit),inch(69-fit)]],24,11.3)
    label(395,187,'* Check the template and skin edge backing at both ends.',11,brick,'b')
    bx,by,bw = 405,127,360
    seam=bx+bw*(fit-48)/fit
    rect(bx,by,seam-bx,32,flat,edge,.8)
    rect(seam,by,bx+bw-seam,32,pale,edge,.8)
    label((bx+seam)/2,by+12,'16 1/8″',11.3,ink,'b','c')
    label((seam+bx+bw)/2,by+12,'48″   /   Outer frame bay',11.5,ink,'b','c')
    label(bx,167,'W10',10.3,steel,'b')
    label(bx+bw,167,'W12',10.3,steel,'b','r')
    dim(bx,bx+bw,98,by-3,inch(fit)+' bare frame')
    label(395,75,'Skin spans about '+inch(face_run)+'. Scribe the outer sheet to about '+inch(48-sl.trim)+'.',11,ink,'b')
    label(395,60,'Mirror W11 at W5. Keep the narrow bay at W6 and the wide bay at W4.',10.7,steel)
    line(795,60,795,310,rule,.8)

    label(814,300,'Four blocks at each end',15,ink,'b')
    label(814,276,'Centre heights above the stage floor',11.6,steel,'b')
    for j,h in enumerate((12,48,84,114)):
        xpos=814+94*j
        rect(xpos,237,86,26,'#eee8f8')
        label(xpos+43,245,inch(h),12,border,'b','c')
    label(814,216,'Two ends per flat × two flats = 16 blocks.',11.8,ink,'b')
    label(814,197,'Use the remainder of board 09 after H01 on B03.',11.2,steel)
    callout(814,60,374,119,'HOLD BEFORE SHORTENING W5 OR W11',
            'Check the bare joints full size before adding skins. Confirm block contact and skin edge backing at W5, W7, W9 and W11. Have the shop verify fixings, bracing and stability before cutting.',True,11.25)
    c.showPage()


pillar_page()
