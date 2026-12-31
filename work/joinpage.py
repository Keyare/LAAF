"""W08. Draw the three W8 upper panels using the saved face-frame members."""
import json


def upper_panel_page():
    rail, toggle = '#BB6A17', '#4D82A8'
    header(8, 'W8   /   Three upper panels',
           'Front elevation from the audience. Measure horizontally from the left edge of W8 and vertically from the stage floor. Each panel has its own full-width rails.',
           'W8 framing on F02    /    Alcoves on W05–07')
    label(36, 653, 'Top rails   /   One piece per panel', 15.2, ink, 'b')
    for x, col, name in [(550, rail, 'Rail'), (633, teal, 'Stile'), (722, toggle, 'Skin support')]:
        swatch(x, 654, col, name)
    label(1188, 653, '252″ overall', 11.8, teal, 'b', 'r')

    def inch(value):
        return number(value) + '″'
    def dotted(x, y, u, v):
        line(x,y,u,v,steel,.85,[1.35,2.2])

    face = json.loads((here/'sticks.json').read_text(encoding='utf8'))
    top = sorted((a,b) for key,kind,_,a,y,b,t in face
                 if key == 'W8' and kind == 'rail' and t == 153)
    assert top == [(0,78.5),(78.5,174.75),(174.75,252)]
    longest = max(piece[2] for piece in face)
    assert longest == max(b-a for a,b in top) == 96.25 and longest <= 144
    panels = [('Left wing',96), ('Centre head',93), ('Right wing',96)]
    k = 4.08
    X = lambda x: 612 + (x-126)*k
    Y = lambda y: 583 + (y-153)*k
    for a,b in top:
        dimension(X(a),X(b),620,inch(b-a),size=12.4)
    for x in [top[0][0]] + [b for a,b in top]:
        dotted(X(x),Y(153)+2,X(x),624)
        txt = inch(x)
        width = measure(txt,10.9,'b') + 11
        rect(X(x)-width/2,592,width,18,mist)
        label(X(x),597,txt,10.9,steel,'b','c')

    rows = []
    for (a,b),(name,base) in zip(top,panels):
        rect(X(a),Y(base),(b-a)*k,(153-base)*k,pale if base==93 else mist)
        members = [q for q in face if q[0]=='W8' and a<=q[3] and q[5]<=b and q[4]>=base]
        rails = [q[2] for q in members if q[1]=='rail']
        verticals = [q[2] for q in members if q[1] in ('stile','infill')]
        assert rails == [b-a]*2 and set(verticals) == {153-base-1.5}
        rows.append([name,inch(153-base),'2 × '+inch(rails[0]),
                     str(len(verticals))+' × '+inch(verticals[0]),inch(base)])
    for key,kind,_,a,y,b,t in face:
        if key != 'W8' or t<=90:
            continue
        color = {'rail':rail,'toggle':toggle}.get(kind,teal)
        rect(X(a),Y(max(y,90)),(b-a)*k,(t-max(y,90))*k,color,ink,.38)
    for a,_ in top[1:]:
        line(X(a),Y(152.25),X(a),Y(153),ink,1.25)
    for y in (153,120,96):
        dotted(77,Y(y),X(0)-3,Y(y))
        label(72,Y(y)-4,inch(y),11,steel,'b','r')
    for x,name in [(9.75,'Left wing'),(114.625,'Centre head'),(237.4,'Right wing')]:
        label(X(x),Y(137)-4,name,11.8,ink,'b','c')
    for x,base,caption in [(39,96,'Left wing starts at 96″'),
                           (126.625,93,'Recess opening reaches 93″'),
                           (214,96,'Right wing starts at 96″')]:
        dotted(X(x),Y(base)-1,X(x),315)
        label(X(x),301,caption,11.3,steel,'b','c')
    line(36,285,1188,285,rule,.9)

    label(36,258,'Cut sizes   /   Upper panels only',14.6,ink,'b')
    table(36,242,642,[10,135,240,376,520],
          ['PANEL','HEIGHT','TOP + BOTTOM','VERTICALS','BASE HEIGHT'],
          rows,26,11.5)
    paragraph(36,117,636,
              'The wings sit above the lower frames at 96″. The centre head starts 3″ lower, directly over the recess. All three panels finish at 153″. Keep the paired end stiles where the panels meet.',
              11.6,ink,16)
    label(36,64,'The vertical count includes the intermediate uprights. See F02 for the complete wall.',11.1,steel)
    line(699,61,699,268,rule,.8)
    label(720,258,'Stock check   /   Longest W8 face rail',14.6,ink,'b')
    left,right = 735,1174
    split = left+(right-left)*longest/144
    for x in (left,right):
        dotted(x,189,x,229)
    dimension(left,right,224,'12′ stock   /   144″',size=11.4)
    rect(left,158,right-left,31,mist,steel,.85)
    rect(left,158,split-left,31,'#FAD39B',rail,1)
    label((left+split)/2,170,'Centre head   /   '+inch(longest),11.55,ink,'b','c')
    label((split+right)/2,170,'Remainder',11,steel,'b','c')
    callout(720,59,468,80,'CHECK EACH PIECE AGAINST THE STOCK LENGTH',
            'Every 1×4 in the frame list fits within 12′. The 252″ dimension spans three separate panels. Use the cutting schedule for the board layout.',
            False,11.25)
    c.showPage()


upper_panel_page()
