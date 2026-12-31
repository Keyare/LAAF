"""W12. Execute after pillarpage.py using the alcoves.py canvas and helpers."""

def contact_page():
    import contacts as ct
    import json
    ct.check_frames(json.loads((here/'sticks.json').read_text(encoding='utf-8-sig')))
    added,outline='#59cbb0','#006252'
    post,post_edge='#f3cc89','#945512'
    end,end_edge='#8fbfe4','#295f87'
    touch='#b02e43'
    wedge,wedgeline='#d9c1ef','#713f95'
    header(12,'Pillars   /   Timber contact before skinning',
           'Plans at 114″ above the stage. Audience below. Pale outlines show the frame footprint. Solid pieces cross the cut. Trial fit the bare wood first.',
           'W14, W12 and W10 shown    /    Mirror for W2, W4 and W6')
    for x,fill,txt in [(38,post,'Pillar stile'),(158,end,'Flat end stile'),(298,added,'Added timber'),
                       (450,wedge,'Angled block')]:
        rect(x,650,18,10,fill)
        label(x+25,650,txt,11.3,ink,'b')
    line(595,655,619,655,touch,3.1)
    label(626,650,'Contact faces',11.3,ink,'b')
    label(1188,650,'Check connections and bracing with the shop before cutting.',11.3,gold,'b','r')
    for x in (418,804):line(x,332,x,635,rule,.8)

    def plan(x0,d0,u,v,k):
        P=lambda x,d:(u+(x-x0)*k,v+(d-d0)*k)
        def piece(x,d,w,t,kind='post'):
            fill,edge={'post':(post,post_edge),'flat':(end,end_edge),
                       'add':(added,outline),'pale':('#fcf6e9','#c3a778'),
                       'ghost':('#eff6fc','#99b8ce')}[kind]
            rect(*P(x,d),w*k,t*k,fill,edge,.85)
        def new(key):
            x,y,d,w,h,t=ct.lookup[key]['box']
            assert y<=114<=y+h
            piece(x,d,w,t,'add')
        def joint(x,d,a,b):
            line(*P(x,d),*P(a,b),touch,3.25)
        def caption(x,d,text,col=ink,size=11.2):
            a,b=P(x,d)
            label(a,b-3.8,text,size,col,'b','c')
        def leader(x,d,tx,ty,text):
            a,b=P(x,d)
            line(a,b,tx,ty+12 if b>ty else ty-6,outline,.9)
            rect(a-1.6,b-1.6,3.2,3.2,outline)
            label(tx,ty,text,11.5,outline,'b','c')
        return P,piece,new,joint,caption,leader

    # At the downstage corner the two flat ends meet different parts
    # of the same pillar return. The shorter blocks fit between the rows.
    label(36,619,'Outer corner    /    W14 and W2',15,ink,'b')
    P,piece,new,joint,cap,lead=plan(197.375,69.125,106,441,17)
    piece(197.375,69.125,7.875,1.5,'pale')
    piece(197.375,70.625,1.5,6.375,'pale')
    piece(198.875,70.625,13.5,3.5,'ghost')
    piece(198.875,74.125,3.5,4.25,'ghost')
    for x in (197.375,204.5):piece(x,69.125,.75,1.5)
    for d in (70.625,76.25):piece(197.375,d,1.5,.75)
    piece(198.875,70.625,.75,3.5,'flat')
    piece(198.875,74.125,3.5,.75,'flat')
    new('K10')
    for d in (70.625,74.125):joint(198.875,d,198.875,d+.75)
    cap(201.25,69.875,'W14 front',post_edge)
    cap(200.625,76.6,'W13',end_edge)
    cap(207.55,72.375,'W15',end_edge)
    lead(198.125,74.5,69,561,'K10')
    line(*P(197.375,70.625),67,P(197.375,70.625)[1],steel,.7,[2,2])
    line(*P(197.375,74.125),67,P(197.375,74.125)[1],steel,.7,[2,2])
    dimension(P(197.375,70.625)[1],P(197.375,74.125)[1],72,'3½″',True,11)
    label(36,407,'W2   K01–05      /      W14   K06–10',12.3,outline,'b')
    assert paragraph(36,387,365,'Butt W1 or W15 to the return. Fit five 1½″ infills flush with the next flat’s end stile. Trim 6⅜″ from the pillar end of W1 and W15 skins and 2⅞″ from this end of W3 and W13.',11.4,ink,15.5)>=350

    # The return at W12 is ¼″ longer than at W4. The outer contact and
    # the position of the new upright relative to the front stay the same.
    label(435,619,'Stepped corner    /    W12 and W4',15,ink,'b')
    P,piece,new,joint,cap,lead=plan(185.25,122.375,457,464,18.6)
    piece(185.25,122.375,7.875,2,'pale')
    piece(189.25,124.375,9.5,1.5,'pale')
    piece(198.875,120.5,3.5,3.875,'ghost')
    for x in (185.25,192.375):piece(x,122.375,.75,2)
    for x in (189.25,198):piece(x,124.375,.75,1.5)
    piece(198.875,123.625,3.5,.75,'flat')
    new('K20')
    new('K22')
    co=math.cos(math.pi/6)
    tip=131.75+64.125*co
    top=124.375+3.625*co
    far=tip+3.625/2
    poly([P(tip,124.375),P(far,124.375),P(far,top)],wedge,wedgeline,.9)
    def angle(s,t):return P(tip-co*s+t*.5,124.375+.5*s+co*t)
    poly([angle(s,t) for s,t in [(0,.125),(3,.125),(3,3.625),(0,3.625)]],
         '#eff6fc','#99b8ce',.85)
    poly([angle(s,t) for s,t in [(0,.125),(.75,.125),(.75,3.625),(0,3.625)]],
         end,end_edge,.85)
    joint(187.875,124.375,188.625,124.375)
    joint(198.75,124.375,198.75,125.875)
    joint(198.875,124.375,199.5,124.375)
    cap(186.55,126.75,'W11',end_edge,10)
    cap(190.5,123.375,'W12',post_edge)
    cap(194.25,125.125,'Setback',post_edge)
    cap(200.625,121.95,'W13',end_edge)
    lead(188.25,123.15,544,434,'K20')
    lead(199.125,125.1,720,569,'K22')
    line(*P(199.2,124.375),767,553,touch,.8)
    label(769,559,'⅝″',11.4,touch,'b','c')
    line(*P(185.25,122.375),457,440,steel,.7,[2,2])
    line(*P(187.875,122.375),P(187.875,122.375)[0],440,steel,.7,[2,2])
    dimension(457,P(187.875,122.375)[0],443,'2⅝″',False,10.6)
    label(435,407,'W4   K11–15 + K21      /      W12   K16–20 + K22',12.3,outline,'b')
    assert paragraph(435,387,351,'Fit the five 2″ infills behind the angled blocks. The 48″ toggle also backs a block. The 132″ cleat at the other end meets W3 or W13 over ⅝″. Verify that contact in the shop.',11.4,ink,15.5)>=350

    # Only the W9 start differs from its mirror. The bridge remains
    # square to the pillar and the end stiles have full ¾″ contact.
    label(822,619,'Inner corner    /    W10 and W6',15,ink,'b')
    P,piece,new,joint,cap,lead=plan(123.875,156.355,903,444,18.6)
    piece(123.875,156.355,7.875,1.5,'pale')
    piece(123.875,157.855,1.5,6.375,'pale')
    piece(126.125,158.937,3.5,5.293,'ghost')
    for x in (123.875,131):piece(x,156.355,.75,1.5)
    for d in (157.855,163.48):piece(123.875,d,1.5,.75)
    piece(126.125,158.937,3.5,.75,'flat')
    new('K26')
    joint(125.375,157.855,125.375,158.605)
    joint(126.125,158.937,126.125,159.687)
    cap(127.875,157.105,'W10 front',post_edge)
    cap(127.875,162.3,'W9',end_edge)
    lead(125.75,160.6,891,563,'K26')
    for d in (157.855,161.355):
        line(*P(123.875,d),859,P(123.875,d)[1],steel,.7,[2,2])
    dimension(P(123.875,157.855)[1],P(123.875,161.355)[1],865,'3½″',True,11)
    # The W11 end and triangular block sit opposite the straight bridge.
    def angle(s,t):return P(131.75+co*s+t*.5,156.4375-.5*s+co*t)
    poly([angle(0,0),P(131.75,156.4375+3.625*co),angle(0,3.625)],wedge,wedgeline,.9)
    poly([angle(s,t) for s,t in [(0,.125),(4,.125),(4,3.625),(0,3.625)]],
         '#eff6fc','#99b8ce',.85)
    poly([angle(s,t) for s,t in [(0,.125),(.75,.125),(.75,3.625),(0,3.625)]],
         end,end_edge,.85)
    cap(134.8,156.9,'W11',end_edge)
    label(822,407,'W6   K23–24      /      W10   K25–26',12.3,outline,'b')
    assert paragraph(822,387,359,'Stand a full 1×4 on edge between the return and W7 or W9. Put the 96″ length below the 57″ length. Scribe skins to the bridge edge. Trim about 2⅝″ at W7 and 2 7/16″ at W9.',11.4,ink,15.5)>=350

    line(36,334,1188,334,rule,.9)
    label(36,308,'Infill heights   /   Four sets of five',15.4,ink,'b')
    label(36,287,'Read from the stage floor. Keep every rail and toggle.',11.4,steel)
    marks=['  '.join(f'K{n:02}' for n in range(i,21,5)) for i in range(1,6)]
    inch=lambda value:number(value)+'″'
    rows=[[marks[i],inch(y),inch(y+h),inch(h)] for i,(y,h) in enumerate(ct.gaps)]
    table(36,269,372,[8,141,214,292],['PARTS','FROM','TO','LENGTH'],rows,25,11)
    label(36,96,'K01–10   /   ¾″ × 1½″ return infills',11.4,outline,'b')
    label(36,76,'K11–20   /   ¾″ × 2″ front infills',11.4,outline,'b')
    line(425,62,425,317,rule,.8)
    label(443,308,'26 additional pieces   /   Six 12 ft 1×4s',15.4,ink,'b')
    label(443,287,'Crosscut first. Allow ⅛″ per saw cut. Rip each paired blank into two 1½″ strips.',11.4,steel)
    rows=[]
    for i,groups in enumerate(ct.patterns):
        cuts=' + '.join(inch(ct.lookup[g[0]]['box'][4]) for g in groups)
        ids='   '.join('/'.join(g) for g in groups)
        if i==4:ids='K01–05 paired with K06–10'
        rows.append([str(i+1),cuts,ids,inch(ct.offcuts[i])])
    table(443,269,745,[9,64,351,649],['BOARD','BLANK LENGTHS','PARTS IN CUT ORDER','END LEFT'],rows,22,11.1)
    label(443,95,'K21 and K22 are paired cleats. Leave K23–26 full width. Rip the other single blanks to 2″.',11.4,ink)
    label(443,74,'End drops exclude narrow rip waste. Confirm stock width, fit and fastening before cutting.',11.2,gold,'b')
    c.showPage()

contact_page()
