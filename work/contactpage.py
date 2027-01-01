"""W12. Horizontal sections through the proposed 96″ skin joints."""

def contact_page():
    shared,outline='#59cbb0','#006252'
    post,post_edge='#f3cc89','#945512'
    end,end_edge='#8fbfe4','#295f87'
    seam,seam_edge='#f3daed','#933c80'
    touch='#b02e43'
    header(12,'Pillars   /   One upright at the corner',
           'Horizontal sections 96⅜″ above the stage, looking down through the skin seam. Audience below. Fit the timber before attaching the skins.',
           'W14, W12 and W10 shown    /    Mirror for W2, W4 and W6')
    for x,fill,txt in [(38,shared,'Shared corner'),(178,post,'Other pillar timber'),
                       (342,end,'Adjoining flat'),(485,seam,'2×4 at skin seam')]:
        rect(x,650,18,10,fill)
        label(x+25,650,txt,11.3,ink,'b')
    line(655,655,679,655,touch,3.1)
    label(686,650,'Contact with flat',11.3,ink,'b')
    label(1188,650,'See W09 for the angled blocks and W13 for the bevel.',11.3,steel,'b','r')
    for x in (418,804):line(x,332,x,635,rule,.8)

    def plan(x0,d0,u,v,k):
        P=lambda x,d:(u+(x-x0)*k,v+(d-d0)*k)
        def piece(x,d,w,t,kind='post'):
            fill,edge={'post':(post,post_edge),'flat':(end,end_edge),
                       'shared':(shared,outline),'seam':(seam,seam_edge),
                       'ghost':('#eff6fc','#99b8ce')}[kind]
            rect(*P(x,d),w*k,t*k,fill,edge,.85)
        def joint(x,d,a,b):
            line(*P(x,d),*P(a,b),touch,3.1)
        def caption(x,d,text,col=ink,size=11.2):
            a,b=P(x,d)
            label(a,b-3.8,text,size,col,'b','c')
        def leader(x,d,tx,ty,text,col=outline):
            a,b=P(x,d)
            line(a,b,tx,ty+12 if b>ty else ty-6,col,.9)
            rect(a-1.6,b-1.6,3.2,3.2,col)
            label(tx,ty,text,11.5,col,'b','c')
        return P,piece,joint,caption,leader

    # Left panel. The seams on the two flats meet the back of the front
    # and the inside of the return. The two walls retain their own stiles.
    label(36,619,'Outer corner    /    W14 and W2',15,ink,'b')
    P,piece,joint,cap,lead=plan(197.375,69.125,106,450,17)
    piece(197.375,69.125,.75,1.5,'shared')
    piece(198.125,69.125,6.375,1.5,'seam')
    piece(204.5,69.125,.75,1.5)
    piece(197.375,70.625,1.5,5.625,'seam')
    piece(197.375,76.25,1.5,.75)
    piece(198.875,70.625,13.5,3.5,'ghost')
    piece(198.875,74.125,3.5,4.25,'ghost')
    piece(198.875,70.625,.75,3.5,'flat')
    piece(198.875,74.125,3.5,.75,'flat')
    joint(198.875,70.625,198.875,74.875)
    joint(198.875,70.625,205.25,70.625)
    cap(201.25,69.875,'W14 front',seam_edge)
    cap(200.625,76.6,'W13',end_edge)
    cap(207.55,72.375,'W15',end_edge)
    lead(197.75,69.875,66,479,'Shared')
    label(36,410,'Three uprights per corner',12.3,outline,'b')
    paragraph(36,390,365,'Use the existing end stiles of W1 and W3, or W15 and W13. The two short seam pieces meet the same corner post. Keep the trailing return upright at the back edge.',11.4,ink,15.4)

    # Middle. The short extension sits immediately above the 96″ mask.
    # The post behind the triangular blocks stops at the seam and resumes above.
    label(435,619,'Stepped corner    /    W12 and W4',15,ink,'b')
    P,piece,joint,cap,lead=plan(185.25,122.375,451,502,18.7)
    import sightlines as sl
    poly([P(185.375,122.375),P(186.125,122.375),P(186.125,122.375+sl.edge[2]),
          P(185.375,122.375+sl.edge[1])],post,post_edge,.85)
    piece(186.125,122.375,6.25,2,'seam')
    piece(192.375,122.375,.75,3.5,'shared')
    piece(193.125,124.375,4.875,1.5,'seam')
    piece(198,124.375,.75,1.5)
    piece(198.75,124.375,3.625,1.5)
    piece(198.875,118.75,3.5,4.875,'ghost')
    piece(198.875,123.625,3.5,.75,'flat')
    joint(185.375,122.375+sl.edge[1],186.125,122.375+sl.edge[2])
    joint(198.875,124.375,202.375,124.375)
    cap(189.25,123.375,'W12 front',seam_edge)
    cap(195.5,125.125,'Setback',seam_edge)
    cap(200.625,121.5,'W13',end_edge)
    lead(192.75,123.875,567,461,'Shared 1×4')
    lead(200.75,125.125,713,589,'3⅝″ over mask',post_edge)
    lead(185.75,122.375+(sl.edge[1]+sl.edge[2])/2,511,588,'Bare W11 at bevel',touch)
    label(435,410,'Front, reveal and setback share one post',12.3,outline,'b')
    paragraph(435,390,351,'Scribe the bevel to bare W11 or W5. Extend the setback 3⅝″ over the mask from 96″ to 96¾″ and at the top. The 2″ deep post behind the angled blocks stops and restarts at the seam.',11.4,ink,15.4)

    label(822,619,'Inner corner    /    W10 and W6',15,ink,'b')
    P,piece,joint,cap,lead=plan(123.875,156.375,913,448,18.6)
    piece(123.875,156.375,.75,3.5,'shared')
    piece(124.625,156.375,6.375,3.5,'seam')
    piece(131,156.375,.75,3.5)
    piece(123.875,159.875,2.25,3.625,'seam')
    piece(123.875,163.5,2.25,.75)
    piece(126.125,159.875,3.5,4.375,'ghost')
    piece(126.125,159.875,3.5,.75,'flat')
    joint(126.125,159.875,129.625,159.875)
    joint(126.125,159.875,126.125,164.25)
    cap(127.875,158,'W10 front',seam_edge)
    cap(125,161.65,'2¼″',seam_edge)
    cap(127.875,162.3,'W9',end_edge)
    lead(124.25,158,867,517,'Shared')
    lead(131.375,158.5,1121,558,'Block post',post_edge)
    lead(126.125,164.25,1111,605,'Skin stop at 4⅜″',touch)
    label(822,410,'Bare timber meets on both faces',12.3,outline,'b')
    paragraph(822,390,359,'Keep the front 3½″ deep. Rip the return rails, upright, splice and 96″ seam piece to 2¼″. Stop the W7 or W9 skin 4⅜″ from the pillar end of the flat. See W09 for the fitted skins.',11.4,ink,15.4)

    line(36,333,1188,333,rule,.9)
    label(36,306,'Skin joint   /   96″ above stage',15.4,ink,'b')
    label(36,285,'Each pillar takes one front piece and one return or setback piece. Dimensions in inches.',11.4,steel)
    rows=[['W2 / W14','6⅜″','1½″','5⅝″','1½″'],
          ['W4 / W12','6¼″','2″','4⅞″','1½″'],
          ['W6 / W10','6⅜″','3½″','3⅝″','2¼″']]
    table(36,265,575,[9,135,243,345,487],
          ['PILLARS','FRONT CUT','DEPTH','SIDE CUT','DEPTH'],rows,28,12.2)
    callout(36,64,575,75,'12 SHORT PIECES FROM 2×4 STOCK',
            'Keep the 1½″ face against the skin. Centre the joint so each sheet has ¾″ of backing. Rip to the depth shown for each frame.',False,11.6)
    line(630,61,630,312,rule,.8)
    label(648,306,'Where the timber meets',15.4,ink,'b')
    for i,(a,b) in enumerate([
        ('Bottom and top','Use the end rails to meet the straight flats. At the stepped pair the mask fills the lower corner.'),
        ('96″ joint','Fit the short pieces between uprights. Omit intermediate toggles on these narrow pillar faces only.'),
        ('W2 and W14','Trim the W1 and W15 skins by 6⅜″ at the pillar. Trim the W3 and W13 skins by 2⅞″ at that same end.')]):
        y=277-i*45
        label(648,y,a,11.6,teal,'b')
        paragraph(762,y,426,b,11.5,ink,15.4)
    callout(648,64,540,75,'TRIAL FIT    /    CONNECTIONS FOR REVIEW',
            'Check the dressed sightlines and the W12 setback against the full-size layout. Confirm fixings, stability and anchorage with the shop before building.',True,11.6)
    c.showPage()

contact_page()
