"""W08. The five W8 frames share a 252-inch finished face."""
import json


def upper_panel_page():
    rail, toggle, seam, backer = '#BB6A17', '#185CC0', '#933D82', '#DD731F'
    header(8, 'W8   /   Five frames across the top',
           'Front view. Read offsets from the left edge of the finished W8 face. Heights start at the stage floor. Each frame carries one continuous top rail.',
           'Full elevation on F02    /    Seams and splices on F08')
    label(36, 653, 'Upper framing', 15.2, ink, 'b')
    for x, col, name in [(232, rail, 'Rail'), (303, teal, 'Stile'), (381, toggle, 'Toggle'),
                         (478, seam, '2×4 at seam'), (602, backer, 'Splice backer')]:
        swatch(x, 654, col, name)
    label(1188, 653, '259¼″ frame   /   252″ finished face', 11.8, teal, 'b', 'r')

    def inch(value):
        return number(value) + '″'

    def dotted(x, y, u, v):
        line(x,y,u,v,steel,.85,[1.35,2.2])

    face = [p for p in json.loads((here/'sticks.json').read_text(encoding='utf8')) if p[0]=='W8']
    skins = {p['id']:p for p in json.loads((here/'skins.json').read_text(encoding='utf8')) if p['wall']=='W8'}
    top = sorted((a,b) for _,kind,_,a,y,b,t in face if kind == 'rail' and t == 153)
    assert top == [(-3.625,44.375),(44.375,78.5),(78.5,174.75),(174.75,207.625),(207.625,255.625)]
    assert max(b-a for a,b in top)==96.25
    assert skins['W8GT2']['x']==189.875
    assert any(kind=='stile' and (a+b)/2==189.875 and t>150 for _,kind,_,a,y,b,t in face)
    panels = [('Left outer',['AT']), ('Left niche',['CT']), ('Centre head',['D','E','F']),
              ('Right niche',['GT','GT2']), ('Right outer',['HT'])]
    k = 4.02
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
    for (a,b),(name,ids) in zip(top,panels):
        base = 93 if name=='Centre head' else 96
        rect(X(a),Y(base),(b-a)*k,(153-base)*k,pale if base==93 else mist)
        widths = [skins['W8'+key]['w'] for key in ids]
        assert sum(widths)==min(252,b)-max(0,a)
        assert all(skins['W8'+key]['y']==base and skins['W8'+key]['h']==153-base for key in ids)
        rows.append([name,inch(b-a),' + '.join(ids),' + '.join(map(inch,widths)),inch(153-base)])
    for _,kind,_,a,y,b,t in face:
        if t<=90:
            continue
        color = {'rail':rail,'toggle':toggle,'seam':seam,'backer':backer}.get(kind,teal)
        rect(X(a),Y(max(y,90)),(b-a)*k,(t-max(y,90))*k,color,ink,.38)
    for a,_ in top[1:]:
        line(X(a),Y(152.25),X(a),Y(153),ink,1.25)
    for y in (153,144,120,96):
        dotted(75,Y(y),X(-3.625)-3,Y(y))
        label(70,Y(y)-4,inch(y),10.8,steel,'b','r')
    for key in ['AT','CT','D','E','F','GT','GT2','HT']:
        p=skins['W8'+key]
        label(X(p['x']+p['w']/2),Y(132)-4,'W8'+key,11.8,ink,'b','c')
    for x,name in [(0,'0″ at skin edge'),(61,'96″ seam'),(126.625,'93″ clear to the head'),
                   (189.875,'189⅞″ at skin joint'),(252,'252″ at skin edge')]:
        dotted(X(x),Y(144 if x in [0,252,189.875] else 93),X(x),315)
        label(X(x),301,name,11.1,steel,'b','c')
    line(36,285,1188,285,rule,.9)

    label(36,258,'One top rail per frame    /    Upper skins by ID',14.6,ink,'b')
    table(36,242,648,[10,119,215,331,551],
          ['FRAME','TOP RAIL','SKIN AFTER W8','VISIBLE WIDTHS','HEIGHT'],
          rows,25,11.5)
    label(36,68,'W8D, E and F start at 93″. The other upper skins start on 2×4 seam rails at 96″.',11.5,steel)
    line(699,61,699,268,rule,.8)
    label(720,258,'Two standard 48″ × 153″ outer frames',14.6,ink,'b')
    paragraph(720,233,464,
              'The left frame reaches 3⅝″ behind W7 and the right frame reaches 3⅝″ behind W9. Both expose 44⅜″ of skin. Check the two direct stile contacts before skinning. The negative offset is measured left of the finished edge.',
              11.8,ink,16)
    callout(720,61,468,93,'RIGHT NICHE    /    KEEP THE JOINT OVER THE JAMB',
            'W8GT and W8GT2 meet over the centre of the niche’s left jamb at 189⅞″. W8CT on the opposite side is a single sheet. Confirm both openings and the finish trim before cutting.',
            False,11.45)
    c.showPage()


upper_panel_page()
