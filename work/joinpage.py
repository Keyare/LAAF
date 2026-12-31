"""W08. Draw after W07 inside alcoves.py, using its canvas, palette and helpers."""
import json


def joint_page():
    violet = '#8057B3'
    lilac = '#F1ECF8'
    amber = '#E6AE5F'
    dark_amber = '#A45A13'
    header(8, 'W8   /   Rail joints and splice plates',
           'X starts at the left end of each wall as seen from the house. Y is height above the stage. D increases backstage from the finished wall face.',
           'Plate stock on B03    /    Frames on F01 and F02')
    label(36, 653, 'Upper W8   /   Three separate top rails', 15.2, ink, 'b')
    rect(621, 654, 17, 5, violet)
    label(645, 653, 'Proposed plates on the back, shown through the framing', 11, ink, 'b')
    label(1188, 653, '252 in. overall', 11.5, teal, 'b', 'r')
    k = 4.08
    X = lambda x: 612 + (x-126)*k
    Y = lambda y: 579 + (y-153)*k
    ends = (0, 78.5, 174.75, 252)
    face = json.loads((here/'sticks.json').read_text(encoding='utf8'))
    rails = sorted((a, b) for key, kind, _, a, y, b, t in face
                   if key == 'W8' and kind == 'rail' and t == 153)
    assert rails == list(zip(ends, ends[1:]))
    for i, (a, b) in enumerate(rails):
        dimension(X(a), X(b), 625, ['78½', '96¼', '77¼'][i], size=12)
    for x in ends:
        line(X(x), Y(153)+2, X(x), 628, rule, .7)
        tag = {0:'0', 78.5:'78½', 174.75:'174¾', 252:'252'}[x]
        rect(X(x)-31, 592, 62, 20, lilac if x in ends[1:3] else mist)
        label(X(x), 598, 'X '+tag, 11, violet if x in ends[1:3] else steel, 'b', 'c')
    for a, b in rails:
        y = 93 if a == 78.5 else 96
        rect(X(a), Y(y), (b-a)*k, (153-y)*k, pale if y == 93 else mist)
    for key, kind, _, a, y, b, t in face:
        if key != 'W8' or t <= 90:
            continue
        col = {'rail':amber, 'toggle':'#7799B3'}.get(kind, teal)
        if kind == 'rail' and a == 78.5:
            col = dark_amber
        rect(X(a), Y(max(y,90)), (b-a)*k, (t-max(y,90))*k, col,
             ink if kind != 'toggle' else None, .43)
    # Rear frame shown in projection at the same elevation as the opening.
    for p in pieces('F','back'):
        x,y,d,w,h,t = p['box']
        if y+h > 90:
            rect(X(x), Y(max(90,y)), w*k, (y+h-max(90,y))*k, '#9BB9BE', steel, .4)
    for plate in r.plates:
        if plate['wall'] == 'W8':
            x,y,d,w,h,t = plate['box']
            rect(X(x), Y(y), w*k, h*k, violet, ink, .65)
            line(X(x+w/2),Y(y),X(x+w/2),Y(y+h),white,1,[2,1.5])
    for y in (153,120,96):
        line(80,Y(y),X(0)-3,Y(y),steel,.65)
        label(74,Y(y)-4,'Y '+str(y),10.8,steel,'b','r')
    for x, name in [(9.75,'Wing'),(114.625,'Centre head'),(237.4,'Wing')]:
        label(X(x),Y(137)-4,name,11.6,ink,'b','c')
    for x, name in [(37, 'Paired rails at 96'),(126.625, 'Top of recess frame at 93'),(215,'Paired rails at 96')]:
        label(X(x), 302, name, 11, steel, 'b', 'c')
    for x in (108.625,144.625):
        line(X(x),Y(89.5),X(x),312,violet,.9)
    for x in (78.5,174.75):
        line(X(x),Y(93),X(x),315,violet,.9)
        label(X(x),302,'Shoulder at 93',10.6,violet,'b','c')
    line(36,285,1188,285,rule,.9)

    label(36,262,'Top view   /   Typical W8 face joint',14.6,ink,'b')
    mid, s, y0 = 207, 19, 118
    y1, y2 = y0+3.5*s, y0+4.25*s
    rect(mid-8*s,y0,8*s,3.5*s,'#FBE4BF',ink,.95)
    rect(mid,y0,8*s,3.5*s,'#F4C885',ink,.95)
    rect(mid-8*s,y0-.125*s,16*s,.125*s,teal)
    rect(mid-6*s,y1,12*s,.75*s,violet,ink,.95)
    line(mid,y1,mid,y2,white,.9,[2,1.5])
    for x in (mid-6*s,mid,mid+6*s):
        line(x,y2+2,x,219,rule,.75)
    dimension(mid-6*s,mid,216,'6')
    dimension(mid,mid+6*s,216,'6')
    label(mid,239,'BACKSTAGE',10,steel,'b','c')
    label(mid,98,'AUDIENCE',10,teal,'b','c')
    for x in (mid-4*s,mid+4*s):
        label(x,y0+1.75*s-4,'3½ in. rail',11.6,ink,'b','c')
    label(382,231,'¾ × 3½ × 12 in. plywood',12,violet,'b')
    paragraph(382,212,218,
              'Centre the proposed plate on the joint. At the top, align its upper edge with the rail. At the shoulder, align its lower edge with the opening.',11.3,ink,14.6)
    label(382,129,'Plate depth from face',11.1,teal,'b')
    label(382,112,'Face frame     D 3⅝ to 4⅜',11.2,ink)
    label(382,95,'Recess back   D 13¾ to 14½',11.2,ink)
    line(611,86,611,269,rule,.8)
    label(632,262,'Plate centres   /   Two per row',14.6,ink,'b')
    label(1188,262,'14 total    /    B03 offcuts',11.2,teal,'b','r')
    table(632,248,556,[10,212,315,425],['LOCATION','FIRST X','SECOND X','ALIGN EDGE AT Y'],[
        ['W3   /   Top', '9','41','Top 132'],
        ['W7   /   Top', '14½','46½','Top 153'],
        ['W8   /   Top', '78½','174¾','Top 153'],
        ['W9   /   Top', '27','59','Top 153'],
        ['W13   /   Top', '9¼','41¼','Top 132'],
        ['W8   /   Shoulders', '78½','174¾','Bottom 93'],
        ['W8   /   Recess back', '108⅝','144⅝','Top 93']
    ], 20.4, 11.2)
    rect(36,55,1152,23,hot)
    label(47,62,'FOR REVIEW',10.7,gold,'b')
    label(143,62,'Keep paired stiles at the frame joints and paired rails at the wing seams. Confirm plate sizes, fastenings, bracing and capacity before building.',11.1,ink)
    c.showPage()


joint_page()
