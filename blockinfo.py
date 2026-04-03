"""Provides block info"""

block_info = {
    # Motion
    "motion_changexby": {
        "structure": [
            {"type": "label", "value": "change x by "},
            {"type": "input", "id": "DX"},
        ],
        "type": "stack",
    },
    "motion_changeyby": {
        "structure": [
            {"type": "label", "value": "change y by "},
            {"type": "input", "id": "DY"},
        ],
        "type": "stack",
    },
    "motion_direction": {
        "structure": [{"type": "label", "value": "direction"}],
        "type": "reporter",
    },
    "motion_glidesecstoxy": {
        "structure": [
            {"type": "label", "value": "glide "},
            {"type": "input", "id": "SECS"},
            {"type": "label", "value": " to x: "},
            {"type": "input", "id": "X"},
            {"type": "label", "value": " y: "},
            {"type": "input", "id": "Y"},
        ],
        "type": "stack",
    },
    "motion_glideto": {
        "structure": [
            {"type": "label", "value": "glide "},
            {"type": "input", "id": "SECS"},
            {"type": "label", "value": " to "},
            {"type": "input", "id": "TO"},
        ],
        "type": "stack",
    },
    "motion_goto": {
        "structure": [
            {"type": "label", "value": "go to "},
            {"type": "input", "id": "TO"},
        ],
        "type": "stack",
    },
    "motion_gotoxy": {
        "structure": [
            {"type": "label", "value": "go to x: "},
            {"type": "input", "id": "X"},
            {"type": "label", "value": " y: "},
            {"type": "input", "id": "Y"},
        ],
        "type": "stack",
    },
    "motion_ifonedgebounce": {
        "structure": [{"type": "label", "value": "if on edge, bounce"}],
        "type": "stack",
    },
    "motion_movesteps": {
        "structure": [
            {"type": "label", "value": "move "},
            {"type": "input", "id": "STEPS"},
            {"type": "label", "value": " steps"},
        ],
        "type": "stack",
    },
    "motion_pointindirection": {
        "structure": [
            {"type": "label", "value": "point in direction "},
            {"type": "input", "id": "DIRECTION"},
        ],
        "type": "stack",
    },
    "motion_pointtowards": {
        "structure": [
            {"type": "label", "value": "point towards "},
            {"type": "input", "id": "TOWARDS"},
        ],
        "type": "stack",
    },
    "motion_setrotationstyle": {
        "structure": [
            {"type": "label", "value": "set rotation style "},
            {"type": "field", "id": "STYLE"},
        ],
        "type": "stack",
    },
    "motion_setx": {
        "structure": [
            {"type": "label", "value": "set x to "},
            {"type": "input", "id": "X"},
        ],
        "type": "stack",
    },
    "motion_sety": {
        "structure": [
            {"type": "label", "value": "set y to "},
            {"type": "input", "id": "Y"},
        ],
        "type": "stack",
    },
    "motion_turnleft": {
        "structure": [
            {"type": "label", "value": "turn left "},
            {"type": "input", "id": "DEGREES"},
            {"type": "label", "value": " degrees"},
        ],
        "type": "stack",
    },
    "motion_turnright": {
        "structure": [
            {"type": "label", "value": "turn right "},
            {"type": "input", "id": "DEGREES"},
            {"type": "label", "value": " degrees"},
        ],
        "type": "stack",
    },
    "motion_xposition": {
        "structure": [{"type": "label", "value": "x position"}],
        "type": "reporter",
    },
    "motion_yposition": {
        "structure": [{"type": "label", "value": "y position"}],
        "type": "reporter",
    },
    # Looks
    "looks_backdropnumbername": {
        "structure": [{"type": "label", "value": "backdrop #"}],
        "type": "reporter",
    },
    "looks_changeeffectby": {
        "structure": [
            {"type": "label", "value": "change "},
            {"type": "field", "id": "EFFECT"},
            {"type": "label", "value": " effect by "},
            {"type": "input", "id": "CHANGE"},
        ],
        "type": "stack",
    },
    "looks_changesizeby": {
        "structure": [
            {"type": "label", "value": "change size by "},
            {"type": "input", "id": "CHANGE"},
        ],
        "type": "stack",
    },
    "looks_cleargraphiceffects": {
        "structure": [{"type": "label", "value": "clear graphic effects"}],
        "type": "stack",
    },
    "looks_costumenumbername": {
        "structure": [{"type": "label", "value": "costume #"}],
        "type": "reporter",
    },
    "looks_goforwardbackwardlayers": {
        "structure": [
            {"type": "label", "value": "go forward "},
            {"type": "field", "id": "FORWARD_BACKWARD"},
            {"type": "label", "value": " "},
            {"type": "input", "id": "NUM"},
            {"type": "label", "value": " layers"},
        ],
        "type": "stack",
    },
    "looks_gotofrontback": {
        "structure": [
            {"type": "label", "value": "go to "},
            {"type": "field", "id": "FRONT_BACK"},
            {"type": "label", "value": " layer"},
        ],
        "type": "stack",
    },
    "looks_hide": {"structure": [{"type": "label", "value": "hide"}], "type": "stack"},
    "looks_nextbackdrop": {
        "structure": [{"type": "label", "value": "next backdrop"}],
        "type": "stack",
    },
    "looks_nextcostume": {
        "structure": [{"type": "label", "value": "next costume"}],
        "type": "stack",
    },
    "looks_say": {
        "structure": [
            {"type": "label", "value": "say "},
            {"type": "input", "id": "MESSAGE"},
        ],
        "type": "stack",
    },
    "looks_sayforsecs": {
        "structure": [
            {"type": "label", "value": "say "},
            {"type": "input", "id": "MESSAGE"},
            {"type": "label", "value": " for "},
            {"type": "input", "id": "SECS"},
            {"type": "label", "value": " seconds"},
        ],
        "type": "stack",
    },
    "looks_seteffectto": {
        "structure": [
            {"type": "label", "value": "set "},
            {"type": "field", "id": "EFFECT"},
            {"type": "label", "value": " effect to "},
            {"type": "input", "id": "VALUE"},
        ],
        "type": "stack",
    },
    "looks_setsizeto": {
        "structure": [
            {"type": "label", "value": "set size to "},
            {"type": "input", "id": "SIZE"},
            {"type": "label", "value": " %"},
        ],
        "type": "stack",
    },
    "looks_show": {"structure": [{"type": "label", "value": "show"}], "type": "stack"},
    "looks_size": {
        "structure": [{"type": "label", "value": "size"}],
        "type": "reporter",
    },
    "looks_switchbackdropto": {
        "structure": [
            {"type": "label", "value": "switch backdrop to "},
            {"type": "input", "id": "BACKDROP"},
        ],
        "type": "stack",
    },
    "looks_switchcostumeto": {
        "structure": [
            {"type": "label", "value": "switch costume to "},
            {"type": "input", "id": "COSTUME"},
        ],
        "type": "stack",
    },
    "looks_think": {
        "structure": [
            {"type": "label", "value": "think "},
            {"type": "input", "id": "MESSAGE"},
        ],
        "type": "stack",
    },
    "looks_thinkforsecs": {
        "structure": [
            {"type": "label", "value": "think "},
            {"type": "input", "id": "MESSAGE"},
            {"type": "label", "value": " for "},
            {"type": "input", "id": "SECS"},
            {"type": "label", "value": " seconds"},
        ],
        "type": "stack",
    },
    # Sound
    "sound_changeeffectby": {
        "structure": [
            {"type": "label", "value": "change "},
            {"type": "field", "id": "EFFECT"},
            {"type": "label", "value": " effect by "},
            {"type": "input", "id": "VALUE"},
        ],
        "type": "stack",
    },
    "sound_changevolumeby": {
        "structure": [
            {"type": "label", "value": "change volume by "},
            {"type": "input", "id": "VOLUME"},
        ],
        "type": "stack",
    },
    "sound_cleareffects": {
        "structure": [{"type": "label", "value": "clear effects"}],
        "type": "stack",
    },
    "sound_play": {
        "structure": [
            {"type": "label", "value": "start sound "},
            {"type": "input", "id": "SOUND_MENU"},
        ],
        "type": "stack",
    },
    "sound_playuntildone": {
        "structure": [
            {"type": "label", "value": "play sound "},
            {"type": "input", "id": "SOUND_MENU"},
            {"type": "label", "value": " until done"},
        ],
        "type": "stack",
    },
    "sound_seteffectto": {
        "structure": [
            {"type": "label", "value": "set "},
            {"type": "field", "id": "EFFECT"},
            {"type": "label", "value": " effect to "},
            {"type": "input", "id": "VALUE"},
        ],
        "type": "stack",
    },
    "sound_setvolumeto": {
        "structure": [
            {"type": "label", "value": "set volume to "},
            {"type": "input", "id": "VOLUME"},
            {"type": "label", "value": " %"},
        ],
        "type": "stack",
    },
    "sound_sounds_menu": {
        "structure": [
            {"type": "label", "value": "sounds "},
            {"type": "field", "id": "SOUND_MENU"},
        ],
        "type": "stack",
    },
    "sound_stopallsounds": {
        "structure": [{"type": "label", "value": "stop all sounds"}],
        "type": "stack",
    },
    "sound_volume": {
        "structure": [{"type": "label", "value": "volume"}],
        "type": "reporter",
    },
    # Events
    "event_broadcast": {
        "structure": [
            {"type": "label", "value": "broadcast "},
            {"type": "input", "id": "BROADCAST_INPUT"},
        ],
        "type": "stack",
    },
    "event_broadcastandwait": {
        "structure": [
            {"type": "label", "value": "broadcast "},
            {"type": "input", "id": "BROADCAST_INPUT"},
            {"type": "label", "value": " and wait"},
        ],
        "type": "stack",
    },
    "event_whenbackdropswitchesto": {
        "structure": [
            {"type": "label", "value": "when backdrop switches to "},
            {"type": "input", "id": "BACKDROP"},
        ],
        "type": "hat",
    },
    "event_whenbroadcastreceived": {
        "structure": [
            {"type": "label", "value": "when I receive "},
            {"type": "field", "id": "BROADCAST_OPTION"},
        ],
        "type": "hat",
    },
    "event_whenflagclicked": {
        "structure": [{"type": "label", "value": "when green flag clicked"}],
        "type": "hat",
    },
    "event_whenkeypressed": {
        "structure": [
            {"type": "label", "value": "when "},
            {"type": "field", "id": "KEY_OPTION"},
            {"type": "label", "value": " key pressed"},
        ],
        "type": "hat",
    },
    "event_whenstageclicked": {
        "structure": [{"type": "label", "value": "when stage clicked"}],
        "type": "hat",
    },
    "event_whenthisspriteclicked": {
        "structure": [{"type": "label", "value": "when this sprite clicked"}],
        "type": "hat",
    },
    # Control
    "control_start_as_clone": {
        "structure": [{"type": "label", "value": "when I start as a clone"}],
        "type": "hat",
    },
    "control_create_clone_of": {
        "structure": [
            {"type": "label", "value": "create clone of "},
            {"type": "input", "id": "CLONE_OPTION"},
        ],
        "type": "stack",
    },
    "control_delete_this_clone": {
        "structure": [{"type": "label", "value": "delete this clone"}],
        "type": "stack",
    },
    "control_forever": {
        "structure": [{"type": "label", "value": "forever"}],
        "type": "c",
    },
    "control_if": {
        "structure": [
            {"type": "label", "value": "if "},
            {"type": "input", "id": "CONDITION"},
            {"type": "label", "value": " then"},
        ],
        "type": "c",
    },
    "control_if_else": {
        "structure": [
            {"type": "label", "value": "if "},
            {"type": "input", "id": "CONDITION"},
            {"type": "label", "value": " then"},
        ],  # only c2 block that exists right now, handled properly in conversion code.
        "type": "c2",
    },
    "control_repeat": {
        "structure": [
            {"type": "label", "value": "repeat "},
            {"type": "input", "id": "TIMES"},
        ],
        "type": "c",
    },
    "control_repeat_until": {
        "structure": [
            {"type": "label", "value": "repeat until "},
            {"type": "input", "id": "CONDITION"},
        ],
        "type": "c",
    },
    "control_stop": {
        "structure": [
            {"type": "label", "value": "stop "},
            {"type": "field", "id": "STOP_OPTION"},
        ],
        "type": "stack",
    },
    "control_wait": {
        "structure": [
            {"type": "label", "value": "wait "},
            {"type": "input", "id": "DURATION"},
            {"type": "label", "value": " seconds"},
        ],
        "type": "stack",
    },
    "control_wait_until": {
        "structure": [
            {"type": "label", "value": "wait until "},
            {"type": "input", "id": "CONDITION"},
        ],
        "type": "stack",
    },
    "control_while": {
        "structure": [
            {"type": "label", "value": "while "},
            {"type": "input", "id": "CONDITION"},
        ],
        "type": "c",
    },
    # Sensing
    "sensing_answer": {
        "structure": [{"type": "label", "value": "answer"}],
        "type": "reporter",
    },
    "sensing_askandwait": {
        "structure": [
            {"type": "label", "value": "ask "},
            {"type": "input", "id": "QUESTION"},
            {"type": "label", "value": " and wait"},
        ],
        "type": "stack",
    },
    "sensing_coloristouchingcolor": {
        "structure": [
            {"type": "label", "value": "color "},
            {"type": "input", "id": "COLOR"},
            {"type": "label", "value": " is touching "},
            {"type": "input", "id": "COLOR2"},
            {"type": "label", "value": "?"},
        ],
        "type": "boolean",
    },
    "sensing_current": {
        "structure": [
            {"type": "label", "value": "current "},
            {"type": "field", "id": "CURRENTMENU"},
        ],
        "type": "reporter",
    },
    "sensing_dayssince2000": {
        "structure": [{"type": "label", "value": "days since 2000"}],
        "type": "reporter",
    },
    "sensing_distanceto": {
        "structure": [
            {"type": "label", "value": "distance to "},
            {"type": "input", "id": "DISTANCEMENU"},
        ],
        "type": "reporter",
    },
    "sensing_keypressed": {
        "structure": [
            {"type": "label", "value": "key "},
            {"type": "field", "id": "KEY_OPTION"},
            {"type": "label", "value": " pressed?"},
        ],
        "type": "boolean",
    },
    "sensing_loudness": {
        "structure": [{"type": "label", "value": "loudness"}],
        "type": "reporter",
    },
    "sensing_mousedown": {
        "structure": [{"type": "label", "value": "mouse down?"}],
        "type": "boolean",
    },
    "sensing_mousex": {
        "structure": [{"type": "label", "value": "mouse x"}],
        "type": "reporter",
    },
    "sensing_mousey": {
        "structure": [{"type": "label", "value": "mouse y"}],
        "type": "reporter",
    },
    "sensing_of": {
        "structure": [
            {"type": "input", "id": "PROPERTY"},
            {"type": "label", "value": " of "},
            {"type": "input", "id": "OBJECT"},
        ],
        "type": "reporter",
    },
    "sensing_resettimer": {
        "structure": [{"type": "label", "value": "reset timer"}],
        "type": "stack",
    },
    "sensing_setdragmode": {
        "structure": [
            {"type": "label", "value": "set drag mode "},
            {"type": "field", "id": "DRAG_MODE"},
        ],
        "type": "stack",
    },
    "sensing_timer": {
        "structure": [{"type": "label", "value": "timer"}],
        "type": "reporter",
    },
    "sensing_touchingcolor": {
        "structure": [
            {"type": "label", "value": "touching color "},
            {"type": "input", "id": "COLOR"},
            {"type": "label", "value": "?"},
        ],
        "type": "boolean",
    },
    "sensing_touchingobject": {
        "structure": [
            {"type": "label", "value": "touching "},
            {"type": "input", "id": "TOUCHINGOBJECTMENU"},
            {"type": "label", "value": "?"},
        ],
        "type": "boolean",
    },
    "sensing_username": {
        "structure": [{"type": "label", "value": "username"}],
        "type": "reporter",
    },
    # Operators
    "operator_add": {
        "structure": [
            {"type": "input", "id": "NUM1"},
            {"type": "label", "value": " + "},
            {"type": "input", "id": "NUM2"},
        ],
        "type": "reporter",
    },
    "operator_and": {
        "structure": [
            {"type": "input", "id": "OPERAND1"},
            {"type": "label", "value": " and "},
            {"type": "input", "id": "OPERAND2"},
        ],
        "type": "boolean",
    },
    "operator_contains": {
        "structure": [
            {"type": "input", "id": "STRING1"},
            {"type": "label", "value": " contains "},
            {"type": "input", "id": "STRING2"},
            {"type": "label", "value": "?"},
        ],
        "type": "boolean",
    },
    "operator_divide": {
        "structure": [
            {"type": "input", "id": "NUM1"},
            {"type": "label", "value": " / "},
            {"type": "input", "id": "NUM2"},
        ],
        "type": "reporter",
    },
    "operator_equals": {
        "structure": [
            {"type": "input", "id": "OPERAND1"},
            {"type": "label", "value": " = "},
            {"type": "input", "id": "OPERAND2"},
        ],
        "type": "boolean",
    },
    "operator_gt": {
        "structure": [
            {"type": "input", "id": "OPERAND1"},
            {"type": "label", "value": " > "},
            {"type": "input", "id": "OPERAND2"},
        ],
        "type": "boolean",
    },
    "operator_join": {
        "structure": [
            {"type": "label", "value": "join "},
            {"type": "input", "id": "STRING1"},
            {"type": "label", "value": " "},
            {"type": "input", "id": "STRING2"},
        ],
        "type": "reporter",
    },
    "operator_length": {
        "structure": [
            {"type": "label", "value": "length of "},
            {"type": "input", "id": "STRING"},
        ],
        "type": "reporter",
    },
    "operator_letter_of": {
        "structure": [
            {"type": "label", "value": "letter "},
            {"type": "input", "id": "LETTER"},
            {"type": "label", "value": " of "},
            {"type": "input", "id": "STRING"},
        ],
        "type": "reporter",
    },
    "operator_lt": {
        "structure": [
            {"type": "input", "id": "OPERAND1"},
            {"type": "label", "value": " < "},
            {"type": "input", "id": "OPERAND2"},
        ],
        "type": "boolean",
    },
    "operator_mathop": {
        "structure": [
            {"type": "field", "id": "OPERATOR"},
            {"type": "label", "value": " of "},
            {"type": "input", "id": "NUM"},
        ],
        "type": "reporter",
    },
    "operator_mod": {
        "structure": [
            {"type": "input", "id": "NUM1"},
            {"type": "label", "value": " mod "},
            {"type": "input", "id": "NUM2"},
        ],
        "type": "reporter",
    },
    "operator_multiply": {
        "structure": [
            {"type": "input", "id": "NUM1"},
            {"type": "label", "value": " * "},
            {"type": "input", "id": "NUM2"},
        ],
        "type": "reporter",
    },
    "operator_not": {
        "structure": [
            {"type": "label", "value": "not "},
            {"type": "input", "id": "OPERAND"},
        ],
        "type": "boolean",
    },
    "operator_or": {
        "structure": [
            {"type": "input", "id": "OPERAND1"},
            {"type": "label", "value": " or "},
            {"type": "input", "id": "OPERAND2"},
        ],
        "type": "boolean",
    },
    "operator_random": {
        "structure": [
            {"type": "label", "value": "pick random "},
            {"type": "input", "id": "FROM"},
            {"type": "label", "value": " to "},
            {"type": "input", "id": "TO"},
        ],
        "type": "reporter",
    },
    "operator_round": {
        "structure": [
            {"type": "label", "value": "round "},
            {"type": "input", "id": "NUM"},
        ],
        "type": "reporter",
    },
    "operator_subtract": {
        "structure": [
            {"type": "input", "id": "NUM1"},
            {"type": "label", "value": " - "},
            {"type": "input", "id": "NUM2"},
        ],
        "type": "reporter",
    },
    # Variables / Lists
    "data_addtolist": {
        "structure": [
            {"type": "label", "value": "add "},
            {"type": "input", "id": "ITEM"},
            {"type": "label", "value": " to "},
            {"type": "field", "id": "LIST"},
        ],
        "type": "stack",
    },
    "data_changevariableby": {
        "structure": [
            {"type": "label", "value": "change "},
            {"type": "field", "id": "VARIABLE"},
            {"type": "label", "value": " by "},
            {"type": "input", "id": "VALUE"},
        ],
        "type": "stack",
    },
    "data_deletealloflist": {
        "structure": [
            {"type": "label", "value": "delete all of "},
            {"type": "field", "id": "LIST"},
        ],
        "type": "stack",
    },
    "data_deleteoflist": {
        "structure": [
            {"type": "label", "value": "delete "},
            {"type": "input", "id": "INDEX"},
            {"type": "label", "value": " of "},
            {"type": "field", "id": "LIST"},
        ],
        "type": "stack",
    },
    "data_hidelist": {
        "structure": [
            {"type": "label", "value": "hide list "},
            {"type": "field", "id": "LIST"},
        ],
        "type": "stack",
    },
    "data_hidevariable": {
        "structure": [
            {"type": "label", "value": "hide variable "},
            {"type": "field", "id": "VARIABLE"},
        ],
        "type": "stack",
    },
    "data_insertatlist": {
        "structure": [
            {"type": "label", "value": "insert "},
            {"type": "input", "id": "ITEM"},
            {"type": "label", "value": " at "},
            {"type": "input", "id": "INDEX"},
            {"type": "label", "value": " of "},
            {"type": "field", "id": "LIST"},
        ],
        "type": "stack",
    },
    "data_itemnumoflist": {
        "structure": [
            {"type": "label", "value": "item # of "},
            {"type": "input", "id": "ITEM"},
            {"type": "label", "value": " in "},
            {"type": "field", "id": "LIST"},
        ],
        "type": "reporter",
    },
    "data_itemoflist": {
        "structure": [
            {"type": "label", "value": "item "},
            {"type": "input", "id": "INDEX"},
            {"type": "label", "value": " of "},
            {"type": "field", "id": "LIST"},
        ],
        "type": "reporter",
    },
    "data_lengthoflist": {
        "structure": [
            {"type": "label", "value": "length of "},
            {"type": "field", "id": "LIST"},
        ],
        "type": "reporter",
    },
    "data_listcontainsitem": {
        "structure": [
            {"type": "field", "id": "LIST"},
            {"type": "label", "value": " contains "},
            {"type": "input", "id": "ITEM"},
            {"type": "label", "value": "?"},
        ],
        "type": "boolean",
    },
    "data_replaceitemoflist": {
        "structure": [
            {"type": "label", "value": "replace item "},
            {"type": "input", "id": "INDEX"},
            {"type": "label", "value": " of "},
            {"type": "field", "id": "LIST"},
            {"type": "label", "value": " with "},
            {"type": "input", "id": "ITEM"},
        ],
        "type": "stack",
    },
    "data_setvariableto": {
        "structure": [
            {"type": "label", "value": "set "},
            {"type": "field", "id": "VARIABLE"},
            {"type": "label", "value": " to "},
            {"type": "input", "id": "VALUE"},
        ],
        "type": "stack",
    },
    "data_showlist": {
        "structure": [
            {"type": "label", "value": "show list "},
            {"type": "field", "id": "LIST"},
        ],
        "type": "stack",
    },
    "data_showvariable": {
        "structure": [
            {"type": "label", "value": "show variable "},
            {"type": "field", "id": "VARIABLE"},
        ],
        "type": "stack",
    },
    "data_variable": {
        "structure": [{"type": "label", "value": "VARIABLE"}],
        "type": "reporter",
    },
    # My Blocks (Procedures)
    "procedures_call": {
        "structure": [{"type": "mutation", "id": "proccode"}],
        "type": "special_stack",
    },
    "procedures_definition": {
        "structure": [
            {"type": "label", "value": "def "},
            {"type": "input", "id": "custom_block"},
        ],
        "type": "special_hat",
    },
    "procedures_prototype": {
        "structure": [{"type": "mutation", "value": "proccode"}],
        "type": "stack",
    },
    "argument_reporter_string_number": {
        "structure": [{"type": "field", "id": "VALUE"}],
        "type": "reporter",
    },
    "argument_reporter_boolean": {
        "structure": [{"type": "field", "id": "VALUE"}],
        "type": "boolean",
    },
    # Pen
    "pen_changePenColorParamBy": {
        "structure": [
            {"type": "label", "value": "change pen "},
            {"type": "field", "id": "COLOR_PARAM"},
            {"type": "label", "value": " by "},
            {"type": "input", "id": "VALUE"},
        ],
        "type": "stack",
    },
    "pen_changePenSizeBy": {
        "structure": [
            {"type": "label", "value": "change pen size by "},
            {"type": "input", "id": "SIZE"},
        ],
        "type": "stack",
    },
    "pen_clear": {
        "structure": [{"type": "label", "value": "erase all"}],
        "type": "stack",
    },
    "pen_penDown": {
        "structure": [{"type": "label", "value": "pen down"}],
        "type": "stack",
    },
    "pen_penUp": {"structure": [{"type": "label", "value": "pen up"}], "type": "stack"},
    "pen_setPenColorParamTo": {
        "structure": [
            {"type": "label", "value": "set pen "},
            {"type": "field", "id": "COLOR_PARAM"},
            {"type": "label", "value": " to "},
            {"type": "input", "id": "VALUE"},
        ],
        "type": "stack",
    },
    "pen_setPenColorToColor": {
        "structure": [
            {"type": "label", "value": "set pen color to "},
            {"type": "input", "id": "COLOR"},
        ],
        "type": "stack",
    },
    "pen_setPenSizeTo": {
        "structure": [
            {"type": "label", "value": "set pen size to "},
            {"type": "input", "id": "SIZE"},
        ],
        "type": "stack",
    },
    "pen_stamp": {"structure": [{"type": "label", "value": "stamp"}], "type": "stack"},
}


def get_structure_from_opcode(opcode: str):
    """
    Get the strucutre of a block based on its opcode.

    Args:
        opcode: The opcode to check.

    Returns:
        dict: The structure. Example:
        .. code-block:: python
        [{"type": "label", "value": "item "},
        {"type": "input", "id": "INDEX"},
        {"type": "label", "value": " of "},
        {"type": "field", "id": "LIST"}]

    """
    return block_info[opcode]["structure"]


def get_type_from_opcode(opcode: str):
    """
    Get the type of block based on an opcode.

    Args:
        opcode: The opcode to check.

    Returns:
        str: The block type (e.g., 'hat', 'stack', 'reporter', 'boolean' and specials).
    """
    return block_info[opcode]["type"]
