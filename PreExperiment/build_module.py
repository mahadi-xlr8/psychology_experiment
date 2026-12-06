"""Generate a Builder XML file from the included screen specification."""
from pathlib import Path
import xml.etree.ElementTree as ET
import json
ROOT=Path(__file__).resolve().parent
spec=json.loads((ROOT/'screens.json').read_text())

def code_for(s):
    name=s['name']; key=name+'_key'; field=s.get('field'); py=[]; js=[]
    if field:
        py.append(f"screen_state[{field!r}] = {key}.keys")
        js.append(f"screen_state[{json.dumps(field)}] = {key}.keys;")
        if field!='consent':
            py.append(f"thisExp.addData('screen_{field}', {key}.keys)")
            js.append(f"psychoJS.experiment.addData('screen_{field}', {key}.keys);")
    if field=='consent':
        py += ["if screen_state['consent'] == '1':", "    screen_state['id'] = uuid.uuid4().hex", "    expInfo['participant'] = screen_state['id']", "    thisExp.addData('screen_id', screen_state['id'])", "    thisExp.addData('screen_consent', 'yes')"]
        js += ["if (screen_state.consent === '1') {", "  screen_state.id = (globalThis.crypto && globalThis.crypto.randomUUID) ? globalThis.crypto.randomUUID() : Array.from({length: 32}, () => Math.floor(Math.random()*16).toString(16)).join('');", "  expInfo['participant'] = screen_state.id;", "  psychoJS.experiment.addData('screen_id', screen_state.id);", "  psychoJS.experiment.addData('screen_consent', 'yes');", "}"]
    if 'reject' in s:
        vals=s['reject']; msg='Thank you for your interest. You cannot continue with this study.' if field!='consent' else 'Thank you. You have chosen not to participate.'
        py += [f"if screen_state[{field!r}] in {vals!r}:","    thisExp.abort()",f"    visual.TextStim(win, text={msg!r}, height=0.045, wrapWidth=1.0, alignText='left').draw()", "    win.flip()", "    core.wait(2)","    win.close()", "    core.quit()"]
        js += [f"if ({json.dumps(vals)}.includes(screen_state[{json.dumps(field)}])) {{",f"  return quitPsychoJS({json.dumps(msg)}, false);", "}"]
    if s.get('retry') and field:
        py = ["if screen_state.get('audio_answer') != '1':"] + ['    '+line for line in py]
        js = ["if (screen_state.audio_answer !== '1') {"] + ['  '+line for line in js] + ['}']
    return '\n'.join(py),'\n'.join(js).replace('screen_state', 'globalThis.screen_state')

def build_xml():
    root=ET.Element('PsychoPy2experiment',version='2025.2.0',encoding='utf-8')
    def p(node,name,val,typ='str',updates='constant'):
        ET.SubElement(node,'Param',name=name,val=str(val),valType=typ,updates=updates)
    settings=ET.SubElement(root,'Settings')
    for n,v,t in [('expName','Person3_screening','str'),('Show info dlg','False','bool'),('Experiment info',"{'participant': ''}",'code'),('Full-screen window','True','bool'),('Units','height','str'),('color','black','color'),('colorSpace','rgb','str'),('Enable Escape','True','bool'),('Save csv file','False','bool'),('Save log file','False','bool'),('Save psydat file','False','bool'),('Resources',"['audio/audio_check.wav']",'list'),('Save wide csv file','True','bool')]: p(settings,n,v,t)
    routines=ET.SubElement(root,'Routines'); flow=ET.SubElement(root,'Flow')
    for i,s in enumerate(spec):
        n=s['name']; r=ET.SubElement(routines,'Routine',name=n); ET.SubElement(flow,'Routine',name=n)
        def comp(tag,suffix,params):
            c=ET.SubElement(r,tag,name=n+suffix,plugin='None'); p(c,'name',n+suffix,'code','None'); p(c,'disabled','False','bool','None')
            for a,b,d in params: p(c,a,b,d)
            return c
        common=[('startType','time (s)','str'),('startVal','0','code'),('stopType','duration (s)','str'),('stopVal',str(s.get('duration','')),'code'),('saveStartStop','False','bool')]
        if s.get('retry'):
            common[0] = ('startType', 'condition', 'str')
            common[1] = ('startVal', "screen_state['audio_answer'] != '1'", 'code')
        comp('TextComponent','_text',common+[('text',s['text'],'str'),('font','Arial','str'),('color','white','color'),('colorSpace','rgb','str'),('pos','(0, 0)','list'),('letterHeight',str(s.get('height',0.038)),'code'),('wrapWidth',str(s.get('wrap_width',1.0)),'code'),('units','height','str'),('opacity','1','code'),('ori','0','code')])
        if 'audio' in s:
            audio_common = list(common)
            delay = s.get('audio_delay', 0.7)
            audio_common[1] = ('startVal', f"(screen_state['audio_answer'] != '1') * (t >= {delay})" if s.get('retry') else str(delay), 'code')
            audio_common[3] = ('stopVal', str(round(s['duration'] - delay, 3)), 'code')
            comp('SoundComponent','_audio',audio_common+[('sound',s['audio'],'str'),('volume','1','code'),('forceEndRoutine','False','bool'),('syncScreenRefresh','True','bool')])
        else:
            comp('KeyboardComponent','_key',common+[('allowedKeys',repr(s['keys']),'list'),('store','last key','str'),('forceEndRoutine','True','bool'),('discard previous','True','bool'),('storeCorrect','False','bool'),('syncScreenRefresh','True','bool')])
        py,js=code_for(s)
        begin_py = "if screen_state.get('audio_answer') == '1':\n    continueRoutine = False" if s.get('retry') else ''
        begin_js = "if (globalThis.screen_state.audio_answer === '1') { continueRoutine = false; }" if s.get('retry') else ''
        if s.get('eligibility_gate'):
            begin_py = "if screen_state.get('audio_answer') != '1' and screen_state.get('audio_retry_answer') != '1':\n    thisExp.abort()\n    visual.TextStim(win, text='Thank you for your interest. You cannot continue with this study.', height=0.045, wrapWidth=1.0, alignText='left').draw()\n    win.flip()\n    core.wait(2)\n    win.close()\n    core.quit()\nscreen_state['eligible'] = True\nthisExp.addData('screen_eligible', 1)\nthisExp.addData('screen_audio_pass', 1)\nthisExp.addData('screen_id', screen_state['id'])"
            begin_js = "if (globalThis.screen_state.audio_answer !== '1' && globalThis.screen_state.audio_retry_answer !== '1') { return quitPsychoJS('Thank you for your interest. You cannot continue with this study.', false); }\nglobalThis.screen_state.eligible = true;\npsychoJS.experiment.addData('screen_eligible', 1);\npsychoJS.experiment.addData('screen_audio_pass', 1);\npsychoJS.experiment.addData('screen_id', globalThis.screen_state.id);"

        begin_py = f"{n}_text.alignText = 'left'\n" + begin_py
        begin_js = f"{n}_text.setAlignHoriz('left');\n" + begin_js
        if True:
            c=comp('CodeComponent','_code',[('Code Type','Both','str')]);
            for label in ['Before Experiment','Before JS Experiment','Begin Experiment','Begin JS Experiment','Begin Routine','Begin JS Routine','Each Frame','Each JS Frame','End Routine','End JS Routine','End Experiment','End JS Experiment']:
                value={'Begin Experiment':"import uuid\nscreen_state = {}" if i==0 else '', 'Begin JS Experiment':"globalThis.screen_state = {};" if i==0 else '', 'Begin Routine':begin_py, 'Begin JS Routine':begin_js, 'End Routine':py,'End JS Routine':js}.get(label,'')
                p(c,label,value,'extendedCode')
    ET.indent(root); ET.ElementTree(root).write(ROOT/'screening.psyexp',encoding='utf-8',xml_declaration=True)

if __name__=='__main__':
    build_xml()
    print('Generated screening.psyexp. Open and save in your group PsychoPy version; compile and test locally and online.')
