# Copy and paste your assignment 1 code here#**********************************
# Author:           Nicholas Garcia
# Assignment:       Assignment 01
# Date:             10/21/2026
#
# Description:      This program is designed to use any of the 371 Harmonized
#                   Chorales by J.S. Bach. Using locally sourced musicxml or
#                   calling from the music21 corpus, the program will collect
#                   information about the score to generate meaningful
#                   data.
#
# Revisions:        A01.1 -I made a few revisions. I tried to practice writing
#                   the assignment several times. There were a few comments
#                   that stuck with me from class. There are a few things to
#                   to revise, but I do think that I have a better
#                   handle on how to move forward in the next draft.
#                   Most importantly the program works and information is
#                   accurate
#
#                   A01.2 - I incorporated feedback. I incorporated more
#                   consistency. 
#                   between the ADP and the code. One thing to note is that I 
#                   updated the sample run to reflect information what is
#                   called in music21.  Depending on where the score 
#                   is imported from, measure numbers may be off by -/+ 1-2 
#                   measures. This is because of how incomplete measures
#                   are counted in music 21.  It is trivial, 
#                   because this shows up in performance practice. 
#
#
#
#                   A02.1 - From here The goal is to be able to get 
#                   to the processing this program. This update will 
#                   assign a scale degree integer to each individual pitch for 
#                   each individual voice.The scale degree will
#                   be written into the lyrics container. 
#                   Then the interval difference (% 7) will
#                   then be calculated and written
#                   into the lyrics containter. 
#                   The user will have options to show a score block or 
#                   export a musicxml file. 
#                   I also have updated the doc strings to fit the style 
#                   guide. 
#                   A02.2 - I did organize the code and ordered it to read
#                   more clearly. I also added doc strings for each of the
#                   functions.
#
#                   A02.3.1 - I hand traced the program and built a list of
#                   every user input, then resolved each one like a ticket.
#                   A02.3.2 Input validation now lives inside each input
#                   function. The name, chorale title, and BWV number
#                   functions loop until they receive a valid answer, so
#                   main() only calls them once.
#                   A02.3.3 The score loading menu only accepts '1' or '2' and
#                   repeats until a score loads. A local file path is
#                   checked with try/except, so a bad path returns the
#                   user to the menu instead of crashing.
#                   A02.3.4 The options menu and save options no longer crash.
#                   Blank or invalid choices reprompt the user, option 5
#                   reads the next choice, and saving a file uses
#                   try/except to handle a folder that does not exist.
#
#                   A03.4 - Options 4 and 5 no longer call .show(), which
#                   needs MuseScore and does not display in Codio. The score
#                   block is engraved with Verovio and written into an HTML
#                   page in the workspace. The page can be opened with
#                   Preview Static, or with Preview > Box URL while the
#                   program serves the workspace on port 3000.
#                  
#                  
#                  A04.0.1 - In this update, I have reformatted the code to
#                  consider the user to intentionally. This mean Looking into
#                  being able to show data to the user in meaningful ways. 
#
#
#                  A04.1.1 - This code needs to run in codio at full value. 
#                  in the APD 3 form, the code is bulky trying to operate              
#                  for a personal computer and for the codio workspace 
#                  with little overlap.
#              https://docs.codio.com/common/develop/ide/editing/preview.html                                  
#                  Codio documents being ableo to use HTML for staic content
#                  like SVG and XML. 
#                  
#******************************************************************************


#IF RUNNING THIS PROGRAM IN CODIO IT IS RECOMMENDED TO INSTALL AND UPGRADE
#THE MUSIC21 LIBRARY, AND TO INSTALL VEROVIO FOR SHOWING THE SCORE.

#pip3 install --upgrade music21 verovio
#pip install --upgrade pip


# IMPORT LIBRARIES
from music21 import *
from music21.corpus.chorales import ChoraleListRKBWV
import copy
import verovio
import random


# CONSTANTS

COMPOSER_TAG = 'bach/bwv'
CORPUS_CALL = 'Corpus'
COMPOSER = 'J.S. Bach'
SCORE_PAGE = 'score.html'

#The 371 Harmonized Chorales by J.S. Bach are a collectio of SATB style
#chorales that eample and "realize" species counter point and voice leading
#tules that make up the rules for wester common practice music theory. Music21
#is able to call for these scores. The following constant in an attempt to
#increase the valid responses the listing the possible chorales from the
#publication
BACH_HARMONIZED_CHORALES = ('269', '347', '153.1', '86.6', '267', '281',
                             '17.7', '40.8', '248.12', '38.6', '41.6',
                            '65.2', '33.6', '184.5', '277', '311', '145.5',
                            '318', '351', '302', '153.5', '180.7',  '28.6',
                            '415', '148.6', '20.7=20.11',
                            '308', '36.8', '32.6', '363', '256',
                            '386', '330', '305', '248.53', '385', '352',
                            '115.6', '259', '255', '65.7', '67.7', '8.6',
                            '377', '108.6', '248.09', '416', '26.6', '382',
                            '244.37', '91.6', '429', '122.6', '151.5',
                            '110.7', '121.6', '404', '174.5', '245.03',
                            '133.6', '159.5', '197.10', '245.11', '194.06',
                            '144.3', '280', '39.7', '431', '226.2', '322',
                            '177.5', '6.6', '334', '244.54', '291', '30.6',
                            '248.46', '244.03', '342', '244.44', '245.15',
                            '46.6', '245.14', '197.05', '45.7', '36.4',
                            '56.5', '28.6', '244.62', '57.8', '42.7',
                            '168.6', '194.12', '47.5', '55.5', '87.7',
                            '169.7', '244.15', '16.6', '18.5', '164.6',
                            '43.11', '13.6', '88.7', '244.46', '245.28',
                            '245.40', '245.26', '187.7', '102.7', '245.17',
                            '84.5', '245.37', '419', '244.25', '29.8',
                            '244.10', '244.32', '176.6', '103.6', '244.40',
                            '85.6', '183.5', '268', '104.6', '18.5', '298',
                            '263', '369', '324', '373', '371', '437', '301',
                            '317', '332', '433', '64.8', '248.33', '367',
                            '409', '40.6', '368', '339', '420', '434', '427',
                            '414', '384', '27.6', '379', '154.8', '262',
                            '293', '344', '3.6', '438', '294', '264', '64.2',
                            '366', '288', '313', '326', '401', '309', '300',
                            '341', '355', '62.6', '408', '410', '400', '364',
                            '365', '306', '253', '122.6', '140.7', '265',
                            '319', '14.5', '388', '4.8', '387', '254', '370',
                            '349', '336', '337', '73.5', '321', '424',
                            '123.6', '36.4', '285', '276', '283', '343',
                            '284', '402', '407', '403', '166.6', '328', '412',
                            '295', '266', '299', '275', '426', '329', '405',
                            '383', '126.6', '60.5', '153.9', '372', '406',
                            '413', '338', '391', '346', '290', '316', '333',
                            '374', '286', '350', '273', '296', '297', '154.3',
                            '320', '325', '335', '423', '310', '292', '396',
                            '425', '435', '356', '357', '274', '411', '432',
                            '117.4=117.9', '260', '303', '345', '362', '77.6',
                            '25.6', '64.4', '194.06', '194.12', '378', '42.7',
                            '307', '279', '2.6', '227.1', '361',
                            '144.6', '48.7', '90.5', '389', '353', '161.6',
                            '315', '348', '80.8', '397', '393', '375', '340',
                            '436', '48.3', '304', '89.6', '25.6', '227.7',
                            '127.5', '257', '270', '331', '314', '392', '9.7',
                            '94.8', '101.7', '69a.6', '113.8', '335', '390',
                            '78.7', '19.7', '380', '421', '114.7', '343',
                            '96.6', '5.7', '36.4', '402', '283', '3.6', '267',
                            '245.22', '287', '398', '112.5', '289', '399',
                            '282', '156.6', '339', '325', '323', '40.3',
                            '428', '172.6', '81.7', '83.5', '104.6', '190.7',
                            '373', '251', '252', '136.6', '418', '69.6',
                            '327', '155.5', '258', '24.6', '145a', '179.6',
                            '272', '37.6', '376', '11.6', '248.23', '248.05',
                            '381', '250', '70.11', '103.6', '360', '430',
                            '312', '112.5', '117.4=117.9', '44.7', '358',
                            '422', '10.7', '261', '248.35', '248.12',
                            '248.59', '395', '417', '359', '394', '271',
                            '248.42', '354', '74.8', '278')
    
#MAIN FUNCTION#
def main():
    '''
    The main will run a program that will allow a user to analyize different
    componants of a SATB style chorale by J.S. Bach.
    '''

    print_intro()
    user_name = get_user_name()
    bwvs = []
    chorale_titles = []
    score = None
    bass_part = None

###This is where the menu lopp begins, 
#This is where to connect infomration from what is outlined in the 
#the menu, and waht the lopps profroms.

    print_menu()
    choice = ''
    choice = input("Enter option number: Ex: '0' to quit ").strip()
    while choice != "0":
        if choice == '1':
            bwv = choose_bwv()
            bwvs.append(bwv)
            chorale_title = get_chorale_title(bwv)
            score = get_score_object(bwv)
            bass_part = get_voice_part(score, 3)
            chorale_titles.append(chorale_title)
            print_menu()
            choice = input("Enter option number: Ex: '0' to quit ").strip()
        elif choice == '2':
            if score == None:
                print("\nNo score uploaded. Please Enter a BWV first. "
                    "Option 1.")
            else:
                show_score_structure(score, bass_part)
            print_menu()
            choice = input("Enter option number: Ex: '0' to quit ").strip()
        elif choice == '3':
            if score == None:
                  print("\nNo score uploaded. Please Enter a BWV first. "
                      "Option 1.")
            else:
                print_scale_degrees(score)
            print_menu()
            choice = input("Enter option number: Ex: '0' to quit ").strip()
        elif choice == '4':
            if score == None:
                print("\nNo score uploaded. Please Enter a BWV first. "
                    "Option 1.")
            else:
                print_intervals(score)
            print_menu()
            choice = input("Enter option number: Ex: '0' to quit ").strip()
        elif choice == '5': 
            if score == None:
                print("\nNo score uploaded. Please Enter a BWV first. "
                    "Option 1.")
            else:
                print_condis(score)
            print_menu()
            choice = input("Enter option number: Ex: '0' to quit ").strip()
        elif choice == '6':
            if score == None:
                print("\nNo score uploaded. Please Enter a BWV first. "
                    "Option 1.")
            else:
                scale_degree_block = build_degree_score(score, bwv,
                                                            chorale_title)
                show_score_block(scale_degree_block)
            print_menu()
            choice = input("Enter option number: Ex: '0' to quit ").strip()
        elif choice == '7':
            if score == None:
                print("\nNo score uploaded. Please Enter a BWV first. "
                    "Option 1.")
            else:
                interval_block = build_interval_score(score, bwv, chorale_title)
                show_score_block(interval_block)
            print_menu()
            choice = input("Enter option number: Ex: '0' to quit ").strip()
        elif choice == '8':
            if score == None:
                print("\nNo score uploaded. Please Enter a BWV first. "
                    "Option 1.")
            else:
                print_input_list(user_name, bwvs, chorale_titles)
            print_menu()
            choice = input("Enter option number: Ex: '0' to quit ").strip()
        else:
            print("Please enter a number from 0 to 8. ")
            print_menu()
            choice = input("Enter option number: Ex: '0' to quit ").strip()
    if choice == '0': 
        print("Good Bye!")

def print_intro():
    '''
    Prints the program welcome message
    :param: none
    :return: none
    '''
    print("\nHello! \n"
            "\nThis tool is designed to analyze any one of the "
            "371 Harmonized chorales by J.S. Bach. \nYou will start by "
            "entering your name. Then a menu with a list of options will be "
            "shown. "
            "\nExamples are shown for each input required. ")

def get_user_name():
    '''
    Prompts the user for their name. 
    :param: none
    :return: name of the user, string
    '''
    user_name = ''
    while user_name == '':
        user_name = input("\nPlease enter your name: Ex. Nicholas ").strip()
        if user_name == '':
            print("Try again. Please enter your name: Ex. Nicholas ")
        else:
          print(f"\nHello, {user_name}! ")
    return user_name

def print_menu():
    '''
    Prints the list of menu options for the user.
    :param: none
    :return: choice, integer
    '''
    print("\nOption 1: To enter a BWV and chorale title: Enter '1' ")
    print("Option 2: To show the structural analysis of the score: "
            "Enter '2' ")
    print("Option 3: To show the scale degree analysis in the terminal: "
            "Enter '3' ")
    print("Option 4: To show the interval analysis in the terminal: "
            "Enter '4' ")
    print("Option 5: To show the consonance and dissonance analysis: "
            "Enter '5' ")
    print("Option 6: To show the scale degree analysis score: "
            "Enter '6' ")
    print("Option 7: To show the interval analysis: "
            "Enter '7' ")
    print("Option 8: To show a table of all BWVs entered: Enter '8' ")
    print("Or, enter '0' to quit. ")

def choose_bwv():
    '''
    This function will ask the user if they would like to enter their own 
    BWV or have the tool print a random list of 10 BWV numbers from the stored
    constant. The variable will store each of the BWVs entered by the user 
    in a list. THe function will print a confirmation message with the 
    chorale title for the BWV number. 
    :param:
    :return:
    '''
    bwv = ''
    option = ''
    found = False
    while bwv == '':
        print("\nYou may enter a BWV number of a Bach chorale, or print a "
        "list of BWVs to choose from. "
        "\nEnter a BWV or press '0' to print BWV list ")
        option = input("\nPlease enter option: Ex. 0 ").strip()
        if option == '0':
            bwv_list = []
            i = 0
            bwv_list = random.sample(BACH_HARMONIZED_CHORALES, 10)
            while i < 5:
                print(f"\n{bwv_list[i]:<25} {bwv_list[i + 5]}")
                i += 1
        else:
            i = 0
            found = False
            while i < len(BACH_HARMONIZED_CHORALES) and not found:
                if BACH_HARMONIZED_CHORALES[i] == option:
                    found = True
                else:
                    i += 1
            if found == True and ChoraleListRKBWV().byBWV.get(option) != None:
                bwv = option
            else:
              print("\nTry again. ")
    return bwv

            
def get_chorale_title(bwv):
    '''
    This function will have the most recent bwv input passed down. This will
    be used to search the corpus and print a f-string. The function will 
    also validate the input. 
    :param: bwv
    :return: title of chorale, string
    '''
    chorale = None
    chorale = ChoraleListRKBWV().byBWV.get(bwv)
    chorale_title = ''
    if chorale == None:
        print(f"\nNo title found for BWV: {bwv} ")
    else:
        print(f"\nYou entered BWV.{bwv}, that is: \n'{chorale['title']}'. ")
    while chorale_title == '':
        chorale_title = input(f"\nPlease enter a title for the chorale: Ex: "
                          f" '{chorale['title']}' ").strip()
        if chorale_title == '':
            print("Try again. ")
    return chorale_title

def get_score_object(bwv):
    '''
    Using a perameter, the function will call for the specific score 
    object. 
    :param: bwv, BWV, string
    :return: score: chorale score, score object
    '''
    score = corpus.parse(COMPOSER_TAG + bwv)
    return score

def show_score_structure(score, bass_part):
    '''
    This function will take in two perameters. With that inforation
    the function will show an overview of the scores structure. 
    :param: score: chorale score, score object
    :param: bass_part, bass part, part object
    :return: None
    '''
    num_measures = 0
    num_repeats = None
    repeat_loc = []
    num_fermatas = None
    fermata_loc = []
    num_time_signature = 0
    time_signatures = None
    num_key_signatures = 0
    key_signatures = None
    final_pitch = ''
    score_key = None
    num_measures = get_num_measures(bass_part)
    num_repeats = get_num_repeats(bass_part)
    repeat_loc = get_repeat_loc(bass_part)
    num_fermatas = get_num_fermatas(bass_part)
    fermata_loc = get_fermata_loc(bass_part)
    num_time_signature = count_time_signature(bass_part)
    time_signatures = get_time_signatures(bass_part)
    num_key_signatures = get_num_key_signatures(bass_part)
    key_signatures = get_key_signatures(bass_part)
    final_pitch = get_final_pitch(bass_part)
    score_key = get_score_key(bass_part, final_pitch, score)

    print(f"\n{'Number/Measures':<25} {'Number/Repeats':<25} "
            f" {'Repeat Location':<25} ")
    print(f" {'-' * 25} {'-' * 25} {'-' * 25} ")
    print(f"{num_measures:<25} {num_repeats:<25} "
            f" {str(repeat_loc):<25} ")
    print(f"\n{'Number/Fermatas':<25} {'Fermata Location':<25} "
            f" {'Number/Time Signatures':<25}")
    print(f" {'-' * 25} {'-' * 25} {'-' * 25}")
    print(f"{num_fermatas:<25} {str(fermata_loc):<25} "
            f" {num_time_signature:<25}")
    print(f"\n{'Time Signature(s)':<25} {'Number/Key Signatures':<25} " 
            f" {'Key Signature(s)':<25}")
    print(f" {'-' * 25} {'-' * 25} {'-' * 25}")
    print(f"{str(time_signatures):<25} {num_key_signatures:<25} "
            f" {str(key_signatures):<25}")
    print(f"\n{'Final Bass Pitch':<25} {'Global Key':<25}") 
    print(f" {'-' * 25} {'-' * 25} ")
    print(f"{final_pitch:<25} {str(score_key):<25}") 

def get_voice_part(score, part_number):
    '''
    The individual voice parts needs to be separated and copied. The lyrics
    container needs to be emptied and then returned.
    :param: score: chorale score, score object
    :param: voice: part_number: index of the voice parts in SATB order
    :return: part, voice part, part object
    '''
    part = None
    notes = None
    part = copy.deepcopy(score.parts[part_number])
    notes = part.recurse().notesAndRests
    index = 0
    while index < len(notes):
        notes[index].lyrics = []
        index = index + 1
    return part

def get_num_measures(bass_part):
    '''
    Searches through the bass part to identify the 'Measure' elements, then
    returns the number of 'Measure' elements.
    :param: bass_part: bass part, part object
    :return: number of measures, int
    '''
    num_measures = 0
    count_measures = 0
    count_measures = bass_part.recurse().getElementsByClass('Measure')
    num_measures = len(count_measures)
    return num_measures

def get_num_repeats(bass_part):
    '''
    Searches through the bass part to identify the 'Repeat' elements, then
    returns the number of 'Repeat' elements.
    :param: bass_part, bass part, part object
    :return: number of repeats, int
    '''
    num_repeats = 0
    count_repeats = 0
    count_repeats = bass_part.recurse().getElementsByClass('Repeat')
    num_repeats = len(count_repeats)
    return num_repeats

def get_repeat_loc(bass_part):
    '''
    Searches through the bass part to identify the 'Repeat' elements, then
    finds the measure number the 'Repeat' element is located.
    :param: bass_part, bass part, part object
    :return: repeat location, list
    '''
    repeats = 0
    repeats = bass_part.recurse().getElementsByClass('Repeat')
    repeat_loc = []
    index = 0
    while index < len(repeats):
        repeat_loc.append(repeats[index].measureNumber)
        index = index + 1
    return repeat_loc

def get_num_fermatas(bass_part):
    '''
    Searches through each of the bass part's notes and rest objects to look for
    fermatas. When the search finds a fermata it will count it. 
    :param: bass_part, bass part, part object
    :return: total number of fermatas, int
    '''
    num_fermatas = 0
    find_fermatas = 0
    find_fermatas = bass_part.recurse().notesAndRests
    index = 0
    while index < len(find_fermatas):
        find = 0
        find = find_fermatas[index].expressions
        find_index = 0
        while find_index < len(find):
            if isinstance(find[find_index], expressions.Fermata):
                num_fermatas = num_fermatas + 1
            find_index = find_index + 1
        index = index + 1
    return num_fermatas

def get_fermata_loc(bass_part):
    '''
    Searches the bass part's notes and rest objects to look for
    measure number where each fermata is found. 
    :param: bass_part, bass part, part object
    :return: fermata location, list
    '''
    find_fermatas = 0
    fermata_loc = []
    find_fermatas = bass_part.recurse().notesAndRests
    index = 0
    while index < len(find_fermatas):
        find = 0
        find = find_fermatas[index].expressions
        find_index = 0
        while find_index < len(find):
            if isinstance(find[find_index], expressions.Fermata):
                fermata_loc.append(find_fermatas[index].measureNumber)
            find_index = find_index + 1
        index = index + 1
    return fermata_loc

def count_time_signature(bass_part):
    '''
    Searches the bass part for the 'Time Signature,' then counts them.
    :param: bass_part, bass part, part object
    :return: number of time signatures, int
    '''
    time_signature = 0
    num_time_signature = 0
    time_signature = bass_part.recurse().getElementsByClass('TimeSignature')
    num_time_signature = len(time_signature)
    return num_time_signature

def get_time_signatures(bass_part):
    '''
    Searches the bass part for 'Time Signature' then
    return the 'Time Signature' itself. 
    :param: bass_part, bass part, part object
    :return: all time signatures, list
    '''
    time_signature = 0
    time_signatures = []
    time_signature = bass_part.recurse().getElementsByClass('TimeSignature')
    index = 0
    while index < len(time_signature):
        time_signatures.append(time_signature[index].ratioString)
        index = index + 1
    return time_signatures

def get_num_key_signatures(bass_part):
    '''
    Searches the bass part using the 'getElementsByClass' method to look for 
    'Key signature,' count the number and return the number of keysignatures 
    in score.
    :param: bass_part, bass part, part object
    :return: number of key signatures, int
    '''
    key_signatures = 0
    num_key_signatures = 0
    key_signatures = bass_part.recurse().getElementsByClass('KeySignature')
    num_key_signatures = len(key_signatures)
    return num_key_signatures

def get_key_signatures(bass_part):
    '''
    Searches the bass part using the 'getElementsByClass' method to look for 
    'Key signature,' then return a list of as a +/- integer that is converted
    to a string. 
    :param: bass_part, bass part, part object
    :return: list of key signatures, string
    '''
    key_signature = 0
    key_signatures = []
    key_signature = bass_part.recurse().getElementsByClass('KeySignature')
    index = 0
    while index < len(key_signature):
        count = key_signature[index].sharps
        if count >= 0:
            key_signatures.append(str(count)+ " sharp(s)")
        else:
            key_signatures.append(str(abs(count))+ " flat(s)")
        index = index + 1
    return key_signatures

def get_final_pitch(bass_part):
    '''
    Searches the bass voice for last note in the list. Then returns that
    pitch name. 
    :param: bass_part, bass part, part object
    :return: final bass pitch, string
    '''
    notes = 0
    final_pitch = ''
    notes = bass_part.recurse().getElementsByClass('Note')
    final_pitch = notes[len(notes)-1].name
    return final_pitch

def get_score_key(bass_part, final_pitch, score):
    '''
    This will compare the last key signature in the list of key signatures,
    name both the major and minor keys to compare with the final bass pitch.
    :param: bass_part, bass part, part object
    :param: final_pitch, final bass pitch, string
    :return: global key center, string
    '''
    key_signature = 0
    last_key_signature = 0
    score_key = None
    key_signature = bass_part.recurse().getElementsByClass("KeySignature")
    last_key_signature = key_signature[len(key_signature)-1]
    final_bass_pitch = final_pitch
    major_key  = last_key_signature.asKey('major')
    minor_key = last_key_signature.asKey('minor')
    if final_bass_pitch == major_key.tonic.name:
        score_key = major_key
    elif final_bass_pitch == minor_key.tonic.name:
        score_key = minor_key
    else:
        score_key = score.analyze('key')
    return score_key
    
def get_offsets(voice):
    '''
    Looks through the voice parts to find the notes and builds a list of start
    times for each note.
    :param: voice_parts, any voice part, part object
    :return: the starting time of each pitch, list
    '''
    notes = 0
    offsets = []
    notes = voice.recurse().getElementsByClass('Note')
    index = 0
    while index < len(notes):
        offsets.append(notes[index].getOffsetInHierarchy
                       (voice))
        index = index + 1
    return offsets

def get_scale_degrees(voice, score_key):
    '''
    Searches the voice part using the scale degree method to compare the notes
    in the voice part to the key signature. 
    :param: voice, voice part, part object
    :param: score_key, global key center, key object
    :return: scale degrees of each voice, list of ints
    '''
    scale_degrees = []
    notes = 0
    notes = voice.recurse().getElementsByClass('Note')
    index = 0
    while index < len(notes):
        note_pitch = 0
        result = 0
        note_pitch = notes[index].pitch
        result = score_key.getScaleDegreeAndAccidentalFromPitch(
            note_pitch)
        scale_degrees.append(result[0])
        index = index + 1
    return scale_degrees

def get_pitches(voice):
    '''
    Creates a list of pitches to from notes
    :param: voice, voice part, part object
    :return: voice pitches, list integer
    '''
    pitches = []
    notes = 0
    notes = voice.recurse().getElementsByClass('Note')
    index = 0
    while index < len(notes):
        pitches.append(notes[index].pitch.ps)
        index = index + 1
    return pitches

def print_scale_degrees(score):
    '''
    
    :param: score, score, part object
    :return: scale degree analysis, f-stringPrints the scale degree analysis for each voice. The voices are layered
    along side the total offsets longside the scaledegree and voice heirarchy.
    '''
    voice_names = []
    voice_names = ['S', 'A', 'T', 'B']
    voice_degrees = []
    scale_degrees = []
    all_offsets = []
    voice_offsets = []
    bass_part = get_voice_part(score, 3)
    final_pitch = get_final_pitch(bass_part)
    score_key = get_score_key(bass_part, final_pitch, score)
    part_number = 0
    while part_number < 4:
        part = get_voice_part(score, part_number)
        offsets = get_offsets(part)
        scale_degrees = get_scale_degrees(part, score_key)
        voice_offsets.append(offsets)
        voice_degrees.append(scale_degrees)
        i = 0
        while i < len(offsets):
              all_offsets.append(offsets[i])
              i += 1
        part_number += 1
    all_offsets.sort()
    table = []
    i = 0
    while i < len(all_offsets):
        if i == 0 or all_offsets[i] != all_offsets[i - 1]:
            table.append(all_offsets[i])
        i += 1
    time_constant = []
    voice = 0
    while voice < 4:
        track = ''
        i = 0
        index = 0
        while index < len(table):
            if (i < len(voice_offsets[voice]) and
                  voice_offsets[voice][i] == table[index]):
                track = track + f"{str(voice_degrees[voice][i]):<4}"
                i += 1
            else:
                track = track + f"{'':<4}"
            index += 1
        time_constant.append(track)
        voice += 1
    print("\nScale Degree Analysis")
    cells = 0
    row = 0
    cells = 16
    row = cells * 4
    start = 0
    end = 0
    while start < len(time_constant[0]):
        end = start + row
        print()
        voice = 0
        while voice < 4:
            print(f"\n{voice_names[voice]}    "
            f" {time_constant[voice][start:end]} ")
            voice += 1
        start = end

def calc_intervals(upper_part, bass_part, score_key):
    '''
    '''
    intervals = []
    combine = []
    number = 0
    upper_off = get_offsets(upper_part)
    bass_off = get_offsets(bass_part)
    upper_degrees = get_scale_degrees(upper_part, score_key)
    bass_degrees = get_scale_degrees(bass_part, score_key)
    upper_pitches = get_pitches(upper_part)
    bass_pitches = get_pitches(bass_part)
    combine = sorted(set(upper_off + bass_off))
    upper_index = 0
    bass_index = 0
    index = 0
    while index < len(combine):
        time = 0
        time = combine[index]
        while (upper_index + 1 < len(upper_off) 
                and upper_off[upper_index + 1] <= time):
            upper_index = upper_index + 1
        while (bass_index + 1 < len(bass_off) 
                and bass_off[bass_index + 1] <= time):
            bass_index = bass_index + 1
        number = ((upper_degrees[upper_index] 
                   - bass_degrees[bass_index]) % 7) + 1 
        if (number == 1 and
            upper_pitches[upper_index] != bass_pitches[bass_index]):
            number = 8
        intervals.append(number)
        index = index + 1
    return intervals

def print_intervals(score):
    '''
    Prints the interval analysis for each voice. The voices are layered
    along side the total offsets longside the scaledegree and voice heirarchy.
    :param: score, score, part object
    :return: scale degree analysis, f-string
    '''
    voice_names = []
    voice_names = ['S', 'A', 'T', 'B']
    voice_intervals = []
    intervals = []
    all_offsets = []
    voice_offsets = []
    bass_part = get_voice_part(score, 3)
    bass_offsets = get_offsets(bass_part)
    final_pitch = get_final_pitch(bass_part)
    score_key = get_score_key(bass_part, final_pitch, score)
    part_number = 0
    while part_number < 3:
        part = get_voice_part(score, part_number)
        offsets = sorted(set(get_offsets(part) + bass_offsets))
        intervals = calc_intervals(part, bass_part, score_key)
        voice_offsets.append(offsets)
        voice_intervals.append(intervals)
        i = 0
        while i < len(offsets):
            all_offsets.append(offsets[i])
            i += 1
        part_number += 1
    voice_offsets.append(bass_offsets)
    voice_intervals.append(get_scale_degrees(bass_part, score_key))
    all_offsets.sort()
    table = []
    i = 0
    while i < len(all_offsets):
        if i == 0 or all_offsets[i] != all_offsets[i - 1]:
            table.append(all_offsets[i])
        i += 1
    time_constant = []
    voice = 0
    while voice < 4:
        track = ''
        i = 0
        index = 0
        while index < len(table):
            if(i < len(voice_offsets[voice]) and 
                voice_offsets[voice][i] == table[index]):
                track = track + f"{str(voice_intervals[voice][i]):<4}"
                i += 1
            else:
                track = track + f"{'':<4}"
            index += 1
        time_constant.append(track)
        voice += 1
    print("\nInterval Analysis")
    cells = 0
    row = 0
    cells = 16
    row = cells * 4
    start = 0
    end = 0
    while start < len(time_constant[0]):
        end = start + row
        print()
        voice = 0
        while voice < 4:
            print(f"\n{voice_names[voice]}    "
            f" {time_constant[voice][start:end]} ")
            voice += 1
        start = end
      

def get_consonance_dissonance_analysis(voice_intervals):
    '''
    Checks each interval in the passed down voice part. Then stores
    a boolean representing consonance and dissonant intervals.
    :param: voice_part_intervals, voice part, list of integers
    :return: results, list of lists, [interval: bolean]
    '''
    consonat_intervals = [1, 3, 5, 6, 8]
    dissonant_intervals = [2, 4, 7]
    results = []
    i = 0
    while i < len(voice_intervals):
        interval = voice_intervals[i]
        if interval in consonat_intervals:
            results.append(int(True))
        elif interval in dissonant_intervals:
            results.append(int(False))
        i += 1
    return results
    
def print_condis(score):
    '''
    This program will pair and combine the consonane and dissonance parameters, 
    and combine that with the offsets to build a table ton display the analysis. 
    :param: alto_condis: voice part, part object
    :param: tenor_condis: voice part, part object
    :return: scale degree analysis, f-string
    '''
    voice_names = []
    voice_names = ['S', 'A', 'T', 'B']
    voice_condis = []
    intervals = []
    all_offsets = []
    voice_offsets = []
    bass_part = get_voice_part(score, 3)
    bass_offsets = get_offsets(bass_part)
    final_pitch = get_final_pitch(bass_part)
    score_key = get_score_key(bass_part, final_pitch, score)
    part_number = 0
    while part_number < 3:
        part = get_voice_part(score, part_number)
        offsets = sorted(set(get_offsets(part) + bass_offsets))
        intervals = calc_intervals(part, bass_part, score_key)
        condis = get_consonance_dissonance_analysis(intervals)
        voice_offsets.append(offsets)
        voice_condis.append(condis)
        i = 0
        while i < len(offsets):
            all_offsets.append(offsets[i])
            i += 1
        part_number += 1
    voice_offsets.append(bass_offsets)
    voice_condis.append(get_scale_degrees(bass_part, score_key))
    all_offsets.sort()
    table = []
    i = 0
    while i < len(all_offsets):
        if i == 0 or all_offsets[i] != all_offsets[i - 1]:
            table.append(all_offsets[i])
        i += 1
    time_constant = []
    voice = 0
    while voice < 4:
        track = ''
        i = 0
        index = 0
        while index < len(table):
            if(i < len(voice_offsets[voice]) and 
                voice_offsets[voice][i] == table[index]):
                track = track + f"{str(voice_condis[voice][i]):<4}"
                i += 1
            else:
                track = track + f"{'':<4}"
            index += 1
        time_constant.append(track)
        voice += 1
    print("\nConsonance and Dissonance Analysis")
    cells = 0
    row = 0
    cells = 16
    row = cells * 4
    start = 0
    end = 0
    while start < len(time_constant[0]):
        end = start + row
        print()
        voice = 0
        while voice < 4:
            print(f"\n{voice_names[voice]}    "
            f" {time_constant[voice][start:end]} ")
            voice += 1
        start = end

def build_degree_score(score, bwv, chorale_title):
    '''
    '''
    voices = []
    bass_part = get_voice_part(score, 3)
    final_pitch = get_final_pitch(bass_part)
    score_key = get_score_key(bass_part, final_pitch, score)
    part_number = 0
    while part_number < 4:
        part = get_voice_part(score, part_number)
        scale_degrees = get_scale_degrees(part, score_key)
        voices.append(write_degree_lyrics(part, scale_degrees))
        part_number += 1
    return annotate_degree_score(voices[0], voices[1], voices[2], voices[3],
                                    bwv, chorale_title, COMPOSER)

def write_degree_lyrics(voice, scale_degrees):
    '''
    '''
    notes = 0
    notes = voice.recurse().getElementsByClass('Note')
    i = 0
    while i <len(notes):
        notes[i].addLyric(str(scale_degrees[i]))
        i += 1
    return voice


def write_interval_lyrics(voice, voice_off, bass_off, intervals):
    '''
    Writes each interval into the upper voice at every point where either
    the upper voice or the bass moves. Because the bass can move while the
    upper voice holds a note, the intervals are written as text expressions
    placed at their own offsets in the measure, not as lyrics on the notes.
    :param: voice: upper voice part, part object
    :param: voice_off: the starting time of each upper voice pitch, list
    :param: bass_off: the starting time of each bass pitch, list
    :param: intervals: upper-voice-over-bass interval at each change, list
    :return: written voice part, part object
    '''
    combine = []
    measures = None
    combine = sorted(set(voice_off + bass_off))
    measures = voice.getElementsByClass('Measure')
    index = 0
    while index < len(combine):
        time = combine[index]
        measure_index = 0
        while measure_index < len(measures):
            measure = measures[measure_index]
            start = measure.offset
            end = start + measure.duration.quarterLength
            if start <= time < end:
                label = expressions.TextExpression(str(intervals[index]))
                label.placement = 'below'
                measure.insert(time - start, label)
                measure_index = len(measures)
            measure_index = measure_index + 1
        index = index + 1
    return voice

def build_interval_score(score, bwv, chorale_title):
    '''
    '''
    voices = []
    bass_part = get_voice_part(score, 3)
    bass_offsets = get_offsets(bass_part)
    final_pitch = get_final_pitch(bass_part)
    score_key = get_score_key(bass_part, final_pitch, score)
    part_number = 0
    while part_number < 3: 
        part = get_voice_part(score, part_number)
        offsets = get_offsets(part)
        intervals = calc_intervals(part, bass_part, score_key)
        voices.append(write_interval_lyrics(part, offsets, bass_offsets,
                                                intervals))
        part_number += 1
    bass_degrees = get_scale_degrees(bass_part, score_key)
    voices.append(write_degree_lyrics(bass_part, bass_degrees))
    return annotate_intervals_score(voices[0], voices[1], voices [2],
                                      voices[3], bwv, chorale_title, COMPOSER)


def show_score_block(score_block):
    toolkit = None
    page_file = None
    toolkit = verovio.toolkit()
    toolkit.setOptions({'scale': 40, 'adjustPageHeight': True,
                          'footer': 'none'})
    toolkit.loadFile(str(score_block.write('musicxml')))
    
    page_file = open(SCORE_PAGE, 'w', encoding='utf-8')
    page = 1
    while page <= toolkit.getPageCount():
        page_file.write(toolkit.renderToSVG(page))
        page += 1
    page_file.close()
    print("\nThe score is ready. ")
    print("To view the score, navigate to the menu bar, then select 'View'. ")
    print("Next, select 'File Tree' and navigate to the new "
          f"'{SCORE_PAGE}' file. ")
    print(f"Select the '{SCORE_PAGE}' to highlight, then right-click. " )
    print("Then, select 'view Static'. ")
    print("Enjoy! ")
    



def annotate_degree_score(soprano_degree_lyrics, alto_degree_lyrics,
                            tenor_degree_lyrics, bass_degree_lyrics,
                            bwv, chorale_title, COMPOSER):
    '''
    :param: soprano_degree_lyrics: written voice part, string
    :param: alto_degree_lyrics: written voice part, string
    :param: tenor_degree_lyrics: written voice part, string
    :param: bass_degree_lyrics: written voice part, string
    :param: bwv: BWV, string
    :param: chorale_title: title of chorale, string
    :param: COMPOSER: the name J.S. Bach, string
    :return: a viewable score, score object
    '''
    scale_degree_block = None
    voices = []
    title = ''
    scale_degree_block = stream.Score()
    voices = [soprano_degree_lyrics, alto_degree_lyrics,
                            tenor_degree_lyrics, bass_degree_lyrics]
    title = chorale_title + '\n(BWV' + bwv + ')'
    scale_degree_block.metadata = metadata.Metadata()
    scale_degree_block.metadata.title = title
    scale_degree_block.metadata.composer = COMPOSER
    index = 0
    while index < len(voices):
        scale_degree_block.insert(0, voices[index])
        index = index + 1
    return scale_degree_block

def annotate_intervals_score(soprano_interval_lyrics, alto_interval_lyrics,
                             tenor_interval_lyrics, bass_degree_lyrics,
                             bwv, chorale_title, COMPOSER):
    '''This function will take the parameters passed down and build a score 
    block. 
    :param: soprano_interval_lyrics: written intervals voice part, string
    :param: alto_interval_lyrics: written intervals voice part, string
    :param: tenor_interval_lyrics: written intervals voice part, string
    :param: bass_degree_lyrics: written voice part, string
    :param: bwv: BWV, string
    :param: chorale_title: title of chorale, string
    :param: COMPOSER: the name J.S. Bach, string
    :return: a viewable score, score object
    '''
    interval_block = None
    voices = []
    title = ''
    interval_block = stream.Score()
    voices = [soprano_interval_lyrics, alto_interval_lyrics, 
              tenor_interval_lyrics, bass_degree_lyrics]
    title = chorale_title + '\n(BWV' + bwv + ')'
    interval_block.metadata = metadata.Metadata()
    interval_block.metadata.title = title
    interval_block.metadata.composer = COMPOSER
    index = 0
    while index < len(voices):
        interval_block.insert(0, voices[index])
        index = index + 1
    return interval_block   
 
def print_input_list(user_name, bwvs, chorale_titles):
    print(f"\n{'User Name':<20} {'BWV':<10} {'Chorale Title':<20}")
    print(f"{'-' * 20} {'-' * 10} {'-' * 20}")
    i = 0
    while i < len(bwvs):
        print(f"{user_name:<20} {bwvs[i]:<10} {chorale_titles[i]:<20}")
        i += 1
main()
