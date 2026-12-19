*** Settings ***
Resource    resource.robot
Test Setup    Avaa sovellus
Test Teardown    Sulje istunto


*** Test Cases ***
Etusivu latautuu
    ${response}=    GET On Session    kps    /
    Status Should Be    200    ${response}
    Should Contain    ${response.text}    Kivi
    Should Contain    ${response.text}    Paperi
    Should Contain    ${response.text}    Sakset

Ystävätilassa Kivi voittaa sakset
    Valitse pelitila    friend
    ${response}=    Pelaa ystäväkierros    k    s
    Status Should Be    200    ${response}
    Should Be Equal As Numbers    ${response.json()}[state][ekan_pisteet]    1
    Should Be Equal    ${response.json()}[result]    Sait pisteen!

Tekoälytila palauttaa käyvän siirron
    Valitse pelitila    ai
    ${body}=    Create Dictionary    player=k
    ${response}=    POST On Session    kps    /play    json=${body}
    Status Should Be    200    ${response}
    Should Contain Any    ${response.json()}[opponent]    石    紙    鋏

Peli päättyy kolmanteen pisteeseen kahden voiton johdolla
    Valitse pelitila    friend
    FOR    ${i}    IN RANGE    3
        ${response}=    Pelaa ystäväkierros    k    s
    END
    Should Be Equal As Numbers    ${response.json()}[state][ekan_pisteet]    3
    Should Be True    ${response.json()}[state][peli_paattynyt]
    Should Be Equal    ${response.json()}[state][voittaja]    eka

Pelin nollaus palauttaa pisteet
    Valitse pelitila    friend
    Pelaa ystäväkierros    k    s
    Nollaa peli
    ${response}=    GET On Session    kps    /
    Should Contain    ${response.text}    id="player-score">0
    Should Contain    ${response.text}    id="tie-score">0
    Should Contain    ${response.text}    id="opponent-score">0
