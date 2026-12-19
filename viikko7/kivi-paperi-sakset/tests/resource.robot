*** Settings ***
Library    RequestsLibrary


*** Variables ***
${BASE_URL}    http://127.0.0.1:8000


*** Keywords ***
Avaa sovellus
    Create Session    kps    ${BASE_URL}

Sulje istunto
    Delete All Sessions

Valitse pelitila
    [Arguments]    ${tila}
    ${body}=    Create Dictionary    mode=${tila}
    POST On Session    kps    /mode    data=${body}

Pelaa ystäväkierros
    [Arguments]    ${ensimmäinen}    ${toinen}
    ${body}=    Create Dictionary    player=${ensimmäinen}    opponent=${toinen}
    ${response}=    POST On Session    kps    /play    json=${body}
    RETURN    ${response}

Nollaa peli
    POST On Session    kps    /reset
