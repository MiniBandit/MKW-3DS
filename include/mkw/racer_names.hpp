// SPDX-License-Identifier: LicenseRef-MKW3DS
// Copyright (c) 2026 MiniBandit. See licenses/MKW3DS-LICENSE.txt.
#pragma once
#include <array>
#include <cstddef>
#include <cstdint>
#include "race_flow_layout.hpp"

namespace mkw {
// The names on the results board and the award ceremony: a player's license
// name (online, every player's; offline, the local player's), as the Wii shows
// Mii names. A racer without one shows its character's name.
inline std::array<std::array<char,32>,12> racerNames{};
inline void clearRacerNames(){for(auto& n:racerNames)n[0]=0;}
// name: UTF-16, up to length characters, ending early at 0.
inline void setRacerName(unsigned racer,const uint16_t* name,unsigned length){
    if(racer>=racerNames.size())return;
    auto& out=racerNames[racer];std::size_t at=0;
    for(unsigned i=0;name&&i<length&&name[i];++i){
        const unsigned c=name[i];
        if(c<0x80){if(at+1>=out.size())break;out[at++]=char(c);}
        else if(c<0x800){if(at+2>=out.size())break;out[at++]=char(0xc0|c>>6);out[at++]=char(0x80|(c&63));}
        else if(c<0xd800||c>0xdfff){if(at+3>=out.size())break;out[at++]=char(0xe0|c>>12);out[at++]=char(0x80|((c>>6)&63));out[at++]=char(0x80|(c&63));}
    }
    // A name of only spaces counts as none.
    bool shown=false;for(std::size_t i=0;i<at;++i)shown|=out[i]!=' ';
    out[shown?at:0]=0;
}
inline const char* racerName(unsigned racer,unsigned character){
    if(racer<racerNames.size()&&racerNames[racer][0])return racerNames[racer].data();
    return character<FlowCharacterNames.size()?FlowCharacterNames[character]:"Mii";
}
}
