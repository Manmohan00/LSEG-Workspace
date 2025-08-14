import lseg.data as ld
from datetime import datetime

ld.open_session(name="platform.ldp")


rics = [
    "ULVR.L", "RIO.L","AIRP.PA",
    "SIEGn.DE","SAN.MC","TEF.MC",
    "ZURN.S","VNAn.DE","SGEF.PA","UBSG.S","SHEL.L",
    "SCHN.PA","SAPG.DE","SASY.PA","ROG.S","REDE.MC","PUBP.PA",
    "NOVN.S","NESN.S","MUVGn.DE","LVMH.PA","OREP.PA",
    "PHG.AS","INGA.AS","ITX.MC","IBE.MC","HSBA.L","HEIN.AS","GSK.L",
    "ENAG.MC","DGE.L","DTEGn.DE","BNPP.PA","BAYGn.DE","BASFn.DE","AXAF.PA","AZN.L","ALVG.DE","AIR.PA",
]


fields = [
    'TR.TRESGScore',                    
    'TR.EnvironmentPillarScore',         
    'TR.SocialPillarScore',             
    'TR.GovernancePillarScore',        
    #'TR.ControvCopyrights ',
]

df_esg = ld.get_data(
    universe=rics,
    fields=fields,
    parameters={
         'SDate': '2010-01-01',   
        'EDate': '2024-12-31',  
        'Frq': 'M'                     
    }
)

print(df_esg)
