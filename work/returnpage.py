"""W13-14. Render the shop closures and the designer’s sheet 4 crop."""
def closures():
    import sightlines as sl
    header(13,'Sightline returns   /   W4 and W12',
           'The new ⅛″ strips cover the edge of the pillar facing the angled flat. Fit the timber before skinning. Keep the 8″ front face.',
           'Page 4 plan    /    W09 blocks    /    F07 cuts')
    post,postedge='#85d6c1','#006e5e'
    surface='#9e4425'
    label(36,649,'Enlarged plan    /    W4 from above',15,ink,'b')
    label(615,649,'Two posts and four skins',15,ink,'b')
    line(591,62,591,661,rule,.8)
    # Model X mirrored so W4’s new return reads on the right.
    k=83
    P=lambda x,d:(414-k*x,327+k*d)
    def shape(pts,fill,stroke):
        poly([P(*p) for p in pts],fill,stroke,.9)
    def strip(a,b,c0,c1,fill,stroke):
        shape([(a,c0),(b,c0),(b,c1),(a,c1)],fill,stroke)
    d0,d1,d2=sl.edge
    s0,s1=sl.skin_edge
    strip(.875,4,0,2,'#e9f4f0',postedge)
    strip(0,4,-.125,0,surface,surface)
    shape([(.125,0),(.875,0),(.875,d2),(.125,d1)],post,postedge)
    shape([(0,0),(.125,0),(.125,s1),(0,s0)],'#f4b06e',surface)
    # W5 face and the 30 degree corner block at the same offset.
    u=sl.tip-sl.face
    wall=lambda a,b:(u-a*math.cos(math.pi/6)+b*.5,2+a*.5+b*math.cos(math.pi/6))
    shape([wall(a,b) for a,b in ((sl.trim,0),(3,0),(3,.125),(sl.trim,.125))],surface,surface)
    shape([wall(a,b) for a,b in ((0,.125),(3,.125),(3,.69),(0,.69))],'#c5deef',blue)
    shape([(u,2),(u+.375,2),(u+.375,2+.75*math.cos(math.pi/6))],'#d9c1ef','#753c87')
    label(174,375,'W4 front frame',13,teal,'b','c')
    label(372,424,'1×4 post',12.4,postedge,'b','c',90)
    label(246,306,'8″ front skin   /   audience below',11.5,surface,'b','c')
    label(328,583,'W5',12,blue,'b','c',30)
    line(411,429,454,429,surface,.9)
    label(461,440,'W4R / RT',11,surface,'b')
    label(461,420,'⅛″ skin',11,surface,'b')
    line(370,565,388,618,postedge,.95)
    label(391,617,'30° bevel',11.5,postedge,'b')
    dimension(327,327+2*k,65,'2″',True,12)
    for y in [327,327+2*k]:line(64,y,82,y,steel,.7,[2,2])
    label(36,267,'Profile from a full 1×4',14.5,ink,'b')
    paragraph(36,241,516,'Keep the straight front edge against the back of the 8″ skin. The outside of the post sits ⅛″ inside the front edge. Scribe its rear edge to the bare angled frame. The full-height post replaces the end stiles on this side.',12,ink,17)
    callout(36,69,522,96,'MATCH THE OTHER CORNER',
           'On W4, close the right side toward W5. On W12, close the left side toward W11. Directions are from the audience. Reverse the bevel on the second post.',False,11.8)
    table(615,622,572,[10,132,247,362,467],['PART','MATERIAL','BLANK','BASE','SOURCE'],[
        ['W4 / W12','1×4 post','132″ long','0″','F07, pair'],
        ['W4R','⅛″ skin','3¼″ × 96″','0″','Sheet 32'],
        ['W4RT','⅛″ skin','3¼″ × 36″','96″','Sheet 35'],
        ['W12R','⅛″ skin','3¼″ × 96″','0″','Sheet 33'],
        ['W12RT','⅛″ skin','3¼″ × 36″','96″','Sheet 35']],28,11.6)
    label(615,424,'Trial depths   /   Measured from behind the front skin',14.3,ink,'b')
    table(615,404,572,[10,236,388],['PROFILE','LONG EDGE','SHORT EDGE'],
          [['¾″ post',number(d1)+'″',number(d2)+'″'],['⅛″ side skin',number(s0)+'″',number(s1)+'″']],29,12)
    paragraph(615,285,566,'Scribe the post to bare W5 or W11. Stop the wall skin at the post. Keep the reveal skin shorter so it meets the finished face. Start with a 3¼″ skin blank. Depths are rounded to 1/16″. See W09.',12,ink,17)
    paragraph(615,209,566,'Save one long strip from each of sheets 32 and 33. Crosscut both upper pieces from the last 29⅜″ of sheet 35 after laying out the arch liners. See W06.',12,ink,17)
    callout(615,69,572,92,'CHECK THE VIEW FROM BOTH SIDES OF THE HOUSE',
           'Dry-fit the bare joint and then the skins. Look for exposed wood or daylight along the full height. Confirm the allowable fastening pattern, bracing and setback in the shop.',True,11.7)
    c.showPage()
closures()

def masks_page():
    from pypdf import PdfReader,PdfWriter
    from io import BytesIO
    global c
    main=c
    buf=BytesIO()
    c=canvas.Canvas(buf,pagesize=(1224,792))
    header(14,'Masking flats   /   The four connections',
        'The plan below comes from the designer’s dressed top view. Coloured marks locate the masks. Use the trial dimensions below with the bare elevations.',
        'Liars at a Funeral   /   Page 4   /   16 Dec 2026')
    # Original page 4 at 1650 × 1100 reference coordinates, retained as vectors.
    X=lambda x:52+x-277
    Y=lambda y:665-(y-150)
    for mid,a,b,y,name in [(389,322,457,398,'M1'),(535,484,590,219.5,'M2'),
                            (1137,1084,1191,219.5,'M3'),(1284,1217,1352,398,'M4')]:
        c.saveState()
        c.setStrokeColor(HexColor(teal))
        c.setStrokeAlpha(.68)
        c.setLineWidth(6)
        c.line(X(a),Y(y),X(b),Y(y))
        c.restoreState()
        rect(X(mid)-19,Y(y)+14,38,20,teal)
        label(X(mid),Y(y)+19,name,11.8,white,'b','c')
    label(612,581,'W8',12,teal,'b','c')
    label(612,301,'AUDIENCE',11,steel,'b','c')
    line(36,282,1188,282,rule,.9)
    for x,title,body in [
     (36,'M1 and M4    /    Outer returns',
        'Run each 71″ mask behind W3 or W13. Butt the end into W4 or W12. Leave the last 3⅝″ of mask face bare at the joint. Fit the upper setback over the entrance wall. The mask ends and 24″ rows meet the wall frame.'),
     (428,'M2 and M3    /    Inner returns',
        'Butt each 55¾″ mask against the back of W7 or W9. Line up the 24″, 48″ and 72″ rows for fastening. Keep 32″ clear across each doorway. Verify the upstage position and backstage passage with the installed trim.'),
     (820,'W8    /    Full width behind both walls',
        'Keep 252″ visible. Extend the frame 3⅝″ behind each end for 259¼″ overall. The two outside frames are 48″ wide and show 44⅜″ of skin each. Fit W7 and W9 between W8 and the full-depth W6 and W10 fronts.')]:
        label(x,257,title,14,ink,'b')
        paragraph(x,233,360,body,11.6,ink,15.4)
    callout(36,63,557,79,'TRIAL FIT    /    W7 AND W9',
          'Keep the 72 7/16″ frame and 32″ opening. Stop the skin 4⅜″ from the pillar end and ⅛″ at W8. The fitted face spans 67 15/16″. Check edge backing.',False,11.5)
    callout(608,63,580,79,'CONNECTIONS AND RESTRAINT    /    SHOP REVIEW',
          'Fasten adjoining frames before skinning. The plan shows timber contact only. The venue must confirm hardware, anchorage, bracing and actor routes before use.',True,11.5)
    c.showPage();c.save()
    w=PdfWriter()
    p=w.add_page(PdfReader(buf).pages[0])
    p.merge_page(PdfReader(here/'plan4-detail.pdf').pages[0],over=False)
    p.compress_content_streams()
    w.write(here/'maskplan.pdf')
    c=main
masks_page()
