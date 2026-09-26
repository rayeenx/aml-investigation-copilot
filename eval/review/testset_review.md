# Relecture du jeu de test (brouillon)

Pour chaque question : les passages **attendus** (texte complet) puis les autres passages bien classés par le mode `hybrid`, pour repérer un passage pertinent oublié. Reporte ton verdict dans `testset_review.csv`.


---

## q01 · va_red_flags · behaviour

**A customer splits virtual asset transfers into many small amounts that stay below record-keeping or reporting thresholds.**


**Attendu** `fatf-va-redflags-2020:p7:4` — Red Flag Indicators Related to Transactions > Size and frequency of transactions

> • Structuring VA transactions (e.g. exchange or transfer) in small amounts, or in amounts under record-keeping or reporting thresholds, similar to structuring cash transactions. • Making multiple high-value transactions – • in short succession, such as within a 24-hour period; • in a staggered and regular pattern, with no further transactions recorded during a long period afterwards, which is particularly common in ransomware-related cases; or • to a newly created or to a previously inactive account. • Transferring VAs immediately to multiple VASPs, especially to VASPs registered or operated in another jurisdiction where – • there is no relation to where the customer lives or conducts business; or • there is non-existent or weak AML/CFT regulation. • Depositing VAs at an exchange and then often immediately – • withdrawing the VAs without additional exchange activity to other VAs, which is an unnecessary step and incurs transaction fees; • converting the VAs to multiple types of VAs, again incurring additional transaction fees, but without logical business explanation (e.g. portfolio diversification); or • withdrawing the VAs from a VASP immediately to a private wallet. This effectively turns the exchange/VASP into an ML mixer. • Accepting funds suspected as stolen or fraudulent - • depositing funds from VA addresses that have been identified as holding stolen funds, or VA addresses linked to the holders of stolen funds.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-redflags-2020:p10:1` — Red Flag Indicators > Transactions concerning all users<br>• Transactions involving the use of multiple VAs, or multiple accounts, with no logical business explanation. • Making frequent transfers in a certain period of time (e.g. a day, a week, a month, etc.) to the same VA account – • by more than one person; • from the same IP address by one or more persons; or • concerning large amounts. • Incoming transactions from many unrelated wallets in relativel…


- `fatf-va-rba-2021:p81:1` — Customer due diligence > When to conduct CDD<br>266.Recommendation 10 also describes the scenarios under which FIs must undertake CDD measures, including in the context of establishing business relations, carrying out occasional transactions above the designated threshold (USD/EUR 1 000 for VA transactions), carrying out occasional transactions that are wire transfers as set forth under Recommendation 16 and its Interpretive Note (also USD/EUR …


- `fatf-va-rba-2021:p26:2` — FATF Definitions and Features of the VASP Sector Relevant for AML/CFT > What is a VASP?<br>55. As stated in the FATF Glossary, a “virtual asset service provider” is any natural or legal person who is not covered elsewhere under the Recommendations and as a businessconducts one or more of the following activities or operations for or on behalf of another natural or legal person: i. Exchange between virtual assets and fiat currencies; ii. Exchange between one or more forms of virtual asse…


- `fatf-va-rba-2021:p110:2` — Annex A. Recommendation 15 and its Interpretive Note and FATF Definitions > Interpretative Note to Recommendation 15<br>The same obligations apply to financial institutions when sending or receiving virtual asset transfers on behalf of a customer. 10.Countries should rapidly, constructively, and effectively provide the widest possible range of international co-operation in relation to money laundering, predicate offences, and terrorist financing relating to virtual assets, on the basis set out in Recommendations 37…


- `fatf-va-rba-2021:p24:2` — FATF Definitions and Features of the VASP Sector Relevant for AML/CFT > What is a virtual asset?<br>47. The definition of VA is meant to be interpreted broadly, with jurisdictions relying on the fundamental concepts contained in it to take a functional approach that can accommodate technological advancements and innovative business models. In line with the overall ethos of the FATF Recommendations, these definitions aim for technology neutrality. That is, they should be applied based on the basi…


</details>


---

## q02 · va_red_flags · behaviour

**Several high-value virtual asset transfers are made in short succession, within 24 hours, to a newly created or previously inactive account.**


**Attendu** `fatf-va-redflags-2020:p7:4` — Red Flag Indicators Related to Transactions > Size and frequency of transactions

> • Structuring VA transactions (e.g. exchange or transfer) in small amounts, or in amounts under record-keeping or reporting thresholds, similar to structuring cash transactions. • Making multiple high-value transactions – • in short succession, such as within a 24-hour period; • in a staggered and regular pattern, with no further transactions recorded during a long period afterwards, which is particularly common in ransomware-related cases; or • to a newly created or to a previously inactive account. • Transferring VAs immediately to multiple VASPs, especially to VASPs registered or operated in another jurisdiction where – • there is no relation to where the customer lives or conducts business; or • there is non-existent or weak AML/CFT regulation. • Depositing VAs at an exchange and then often immediately – • withdrawing the VAs without additional exchange activity to other VAs, which is an unnecessary step and incurs transaction fees; • converting the VAs to multiple types of VAs, again incurring additional transaction fees, but without logical business explanation (e.g. portfolio diversification); or • withdrawing the VAs from a VASP immediately to a private wallet. This effectively turns the exchange/VASP into an ML mixer. • Accepting funds suspected as stolen or fraudulent - • depositing funds from VA addresses that have been identified as holding stolen funds, or VA addresses linked to the holders of stolen funds.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-rba-2021:p24:2` — FATF Definitions and Features of the VASP Sector Relevant for AML/CFT > What is a virtual asset?<br>47. The definition of VA is meant to be interpreted broadly, with jurisdictions relying on the fundamental concepts contained in it to take a functional approach that can accommodate technological advancements and innovative business models. In line with the overall ethos of the FATF Recommendations, these definitions aim for technology neutrality. That is, they should be applied based on the basi…


- `eu-tfr-2023-1113:rct30:1` — Recitals<br>(30) Compared to transfers of funds, transfers of crypto-assets can be carried out across multiple jurisdictions at a larger scale and higher speed due to their global reach and technological characteristics. In addition to the pseudo-anonymity of crypto-assets, those features of transfers of crypto-assets offer criminals the opportunity to carry out at high speed large illicit transfers while cir…


- `fatf-va-rba-2021:p111:1` — Glossary<br>A virtual asset is a digital representation of value that can be digitally traded, or transferred, and can be used for payment or investment purposes. Virtual assets do not include digital representations of fiat currencies, securities and other financial assets that are already covered elsewhere in the FATF Recommendations. Virtual asset service provider means any natural or legal person who is n…


- `eu-tfr-2023-1113:rct2:1` — Recitals<br>(2) Regulation (EU) 2015/847 was adopted to ensure that the Financial Action Task Force (FATF) requirements on wire transfer service providers, and in particular the obligation on payment service providers to accompany transfers of funds with information on the payer and the payee, were applied uniformly throughout the Union. The latest changes introduced in June 2019 in the FATF standards on new …


- `fatf-va-redflags-2020:p9:4` — Red Flag Indicators > Case Study 3. Initial deposit inconsistent with customer profile<br>The presence of the following suspicious indicators prompted an FI (bank) to file an STR with authorities, leading to an ML investigation: • transactions inconsistent with the profile of the account holder – in the first two days after a personal account had been created for a young individual, the account received deposits of a commercial nature from different legal persons in large amounts; • tr…


</details>


---

## q03 · va_red_flags · analyst

**Which red flags concern transactions involving multiple virtual assets or multiple accounts with no logical business explanation?**


**Attendu** `fatf-va-redflags-2020:p10:1` — Red Flag Indicators > Transactions concerning all users

> • Transactions involving the use of multiple VAs, or multiple accounts, with no logical business explanation. • Making frequent transfers in a certain period of time (e.g. a day, a week, a month, etc.) to the same VA account – • by more than one person; • from the same IP address by one or more persons; or • concerning large amounts. • Incoming transactions from many unrelated wallets in relatively small amounts (accumulation of funds) with subsequent transfer to another wallet or full exchange for fiat currency. Such transactions by a number of related accumulating accounts may initially use VAs instead of fiat currency. • Conducting VA-fiat currency exchange at a potential loss (e.g. when the value of VA is fluctuating, or regardless of abnormally high commission fees as compared to industry standards, and especially when the transactions have no logical business explanation). • Converting a large amount of fiat currency into VAs, or a large amount of one type of VA into other types of VAs, with no logical business explanation.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-redflags-2020:p7:4` — Red Flag Indicators Related to Transactions > Size and frequency of transactions<br>• Structuring VA transactions (e.g. exchange or transfer) in small amounts, or in amounts under record-keeping or reporting thresholds, similar to structuring cash transactions. • Making multiple high-value transactions – • in short succession, such as within a 24-hour period; • in a staggered and regular pattern, with no further transactions recorded during a long period afterwards, which is part…


- `fatf-va-redflags-2020:p6:3` — Issues to note when reading this Report<br>7. These indicators are specific to the nature of VAs and their associated financial activities, and are by no means exhaustive. Suspicious activities involving the use of VAs may also share similar traits with ML/TF activities involving the use of fiat currency, or other kinds of assets. Reporting entities should therefore consider the risks posed by their customers, products, and operations, as …


- `fatf-va-redflags-2020:p11:2` — Red Flag Indicators > Red Flag Indicators Related to Anonymity<br>13. This set of indicators draws from the inherent characteristics and vulnerabilities associated with the underlying technology of VAs. The various technological features below increase anonymity and add hurdles to the detection of criminal activity by LEAs. These factors make VAs attractive to criminals looking to disguise or store their funds. Nevertheless, the mere presence of these features i…


- `fatf-va-redflags-2020:p11:3` — Red Flag Indicators > Red Flag Indicators Related to Anonymity<br>Use of bank accounts to facilitate these P2P transactions. • Abnormal transactional activity (level and volume) of VAs cashed out at exchanges from P2P platform-associated wallets with no logical business explanation. • VAs transferred to or from wallets that show previous patterns of activity associated with the use of VASPs that operate mixing or tumbling services or P2P platforms. • Transaction…


- `fatf-va-redflags-2020:p17:2` — Red Flag Indicators > Red Flag Indicators in the Source of Funds or Wealth<br>15. As demonstrated by cases submitted by jurisdictions, the misuse of VAs often relates to criminal activities, such as illicit trafficking in narcotics and psychotropic substances, fraud, theft and extortion (including cyber-enabled crimes). Below are common red flags related to the source of funds or wealth linked to such criminal activities: • Transacting with VA addresses or bank cards that a…


</details>


---

## q04 · va_red_flags · behaviour

**Funds are deposited and then immediately withdrawn or converted without any other trading activity.**


**Attendu** `fatf-va-redflags-2020:p7:4` — Red Flag Indicators Related to Transactions > Size and frequency of transactions

> • Structuring VA transactions (e.g. exchange or transfer) in small amounts, or in amounts under record-keeping or reporting thresholds, similar to structuring cash transactions. • Making multiple high-value transactions – • in short succession, such as within a 24-hour period; • in a staggered and regular pattern, with no further transactions recorded during a long period afterwards, which is particularly common in ransomware-related cases; or • to a newly created or to a previously inactive account. • Transferring VAs immediately to multiple VASPs, especially to VASPs registered or operated in another jurisdiction where – • there is no relation to where the customer lives or conducts business; or • there is non-existent or weak AML/CFT regulation. • Depositing VAs at an exchange and then often immediately – • withdrawing the VAs without additional exchange activity to other VAs, which is an unnecessary step and incurs transaction fees; • converting the VAs to multiple types of VAs, again incurring additional transaction fees, but without logical business explanation (e.g. portfolio diversification); or • withdrawing the VAs from a VASP immediately to a private wallet. This effectively turns the exchange/VASP into an ML mixer. • Accepting funds suspected as stolen or fraudulent - • depositing funds from VA addresses that have been identified as holding stolen funds, or VA addresses linked to the holders of stolen funds.


**Attendu** `fatf-va-redflags-2020:p9:3` — Red Flag Indicators Related To Transaction Patterns > Transactions concerning new users

> • Conducting a large initial deposit to open a new relationship with a VASP, while the amount funded is inconsistent with the customer profile. • Conducting a large initial deposit to open a new relationship with a VASP and funding the entire deposit the first day it is opened, and that the customer starts to trade the total amount or a large portion of the amount on that same day or the day after, or if the customer withdraws the whole amount the day after. As most VAs have a transactional limit for deposits, laundering in large amounts could also be done through over-the-counter-trading. • A new user attempts to trade the entire balance of VAs, or withdraws the VAs and attempts to send the entire balance off the platform.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `eu-amlr-2024-1624:art79:2` — CHAPTER VIII - MEASURES TO MITIGATE RISKS DERIVING FROM ANONYMOUS INSTRUMENTS > Article 79 - Anonymous accounts and bearer shares and bearer share warrants<br>However, companies with securities listed on a regulated market or whose shares are issued as intermediated securities either through immobilisation within the meaning of Article 2(1), point (3), of that Regulation or through a direct issuance in dematerialised form within the meaning of Article 2(1), point (4), of that Regulation shall be permitted to issue new and maintain existing bearer shares…


- `fatf-va-redflags-2020:p9:4` — Red Flag Indicators > Case Study 3. Initial deposit inconsistent with customer profile<br>The presence of the following suspicious indicators prompted an FI (bank) to file an STR with authorities, leading to an ML investigation: • transactions inconsistent with the profile of the account holder – in the first two days after a personal account had been created for a young individual, the account received deposits of a commercial nature from different legal persons in large amounts; • tr…


- `fatf-va-redflags-2020:p14:1` — Red Flag Indicators > Case Study 7. Use of decentralised wallet<br>This case demonstrates how criminals make use of decentralised wallet to obfuscate the source of illicit funds generated from illicit drug trafficking activities. In this case, criminals conducted a large quantity of drug sales on the Internet and sought payment not only in fiat currency but also in the form of VAs (Bitcoin, EX-codes, EXMO-cheques). Illicit funds received in fiat currency were con…


- `fatf-va-redflags-2020:p8:1` — Red Flag Indicators > Case Study 1. Multiple immediate transfers of large amount of VAs to overseas VASPs<br>A local VASP submitted STRs following suspicions concerning the purchase of large amounts of VAs by various individuals and their subsequent immediate transfers to VASPs in a foreign jurisdiction. In various instances, the individuals shared the same residential address; and most of the VA addresses were accessed from the same IP address – indicating the potential use of money mules by professiona…


- `fatf-va-redflags-2020:p9:1` — Red Flag Indicators > Case Study 2. Multiple VAs and multiple transfers to foreign VASPs<br>A local VA exchange reported that approximately KRW 400 million (EUR 301 170) was stolen from phishing victims and was ultimately exchanged for VAs as a layering technique. What triggered the reporting was the multiple high-value transactions transferred to a foreign VASP into one single wallet. The stolen funds in fiat currency were first exchanged to three different types of VAs and then deposit…


</details>


---

## q05 · va_red_flags · analyst

**Which red flag indicators relate to the use of mixing or tumbling services?**


**Attendu** `fatf-va-redflags-2020:p11:3` — Red Flag Indicators > Red Flag Indicators Related to Anonymity

> Use of bank accounts to facilitate these P2P transactions. • Abnormal transactional activity (level and volume) of VAs cashed out at exchanges from P2P platform-associated wallets with no logical business explanation. • VAs transferred to or from wallets that show previous patterns of activity associated with the use of VASPs that operate mixing or tumbling services or P2P platforms. • Transactions making use of mixing and tumbling services, suggesting an intent to obscure the flow of illicit funds between known wallet addresses and darknet marketplaces. • Funds deposited or withdrawn from a VA address or wallet with direct and indirect exposure links to known suspicious sources, including darknet marketplaces, mixing/tumbling services, questionable gambling sites, illegal activities (e.g. ransomware) and/or theft reports. • The use of decentralised/unhosted, hardware or paper wallets to transport VAs across borders. • Users entering the VASP platform having registered their Internet domain names through proxies or using domain name registrars (DNS) that suppress or redact the owners of the domain names. • Users entering the VASP platform using an IP address associated with a darknet or other similar software that allows anonymous communication, including encrypted emails and VPNs. Transactions between partners using various anonymous encrypted communication means (e.g. forums, chats, mobile applications, online games, etc.) instead of a VASP. • A large number of seemingly unrelated VA wallets controlled from the same IP-address (or MAC-address), which may involve the use of shell wallets registered to different users to conceal their relation to each other.


**Attendu** `fatf-va-redflags-2020:p17:2` — Red Flag Indicators > Red Flag Indicators in the Source of Funds or Wealth

> 15. As demonstrated by cases submitted by jurisdictions, the misuse of VAs often relates to criminal activities, such as illicit trafficking in narcotics and psychotropic substances, fraud, theft and extortion (including cyber-enabled crimes). Below are common red flags related to the source of funds or wealth linked to such criminal activities: • Transacting with VA addresses or bank cards that are connected to known fraud, extortion, or ransomware schemes, sanctioned addresses, darknet marketplaces, or other illicit websites. • VA transactions originating from or destined to online gambling services. • The use of one or multiple credit and/or debit cards that are linked to a VA wallet to withdraw large amounts of fiat currency (crypto-to-plastic), or funds for purchasing VAs are sourced from cash deposits into credit cards. • Deposits into an account or a VA address are significantly higher than ordinary with an unknown source of funds, followed by conversion to fiat currency, which may indicate theft of funds. • Lack of transparency or insufficient information on the origin and owners of the funds, such as those involving the use of shell companies or those funds placed in an Initial Coin Offering (ICO) where personal data of investors may not be available or incoming transactions from online payments system through credit/pre-paid cards followed by instant withdrawal. • A customer’s funds which are sourced directly from third-party mixing services or wallet tumblers. • Bulk of a customer’s source of wealth is derived from investments in VAs, ICOs, or fraudulent ICOs, etc.


**Attendu** `fatf-va-redflags-2020:p17:3` — Red Flag Indicators > Red Flag Indicators in the Source of Funds or Wealth

> • A customer’s funds which are sourced directly from third-party mixing services or wallet tumblers. • Bulk of a customer’s source of wealth is derived from investments in VAs, ICOs, or fraudulent ICOs, etc. • A customer’s source of wealth is disproportionately drawn from VAs originating from other VASPs that lack AML/CFT controls.


**Attendu** `fatf-va-redflags-2020:p13:2` — Red Flag Indicators > Case Study 6. Use of mixing and tumbling – Helix

> A darknet-based VASP, Helix, provided a mixing or tumbling service that helped customers conceal the source or owners of VAs for a fee over a three-year period. Helix allegedly transferred over 350,000 Bitcoin, with a value at the time of transmission of over USD 300 million. The operator specifically advertised the service as a way to conceal transactions on the darknet from law enforcement. In February 2020, criminal charges including ML conspiracy and operating an unlicensed money transmitting business were brought against an individual who operated Helix. Helix partnered with the darknet marketplace AlphaBay until AlphaBay’s seizure by law enforcement in 2017. Source: United States


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-redflags-2020:p9:2` — Red Flag Indicators > Red Flag Indicators Related To Transaction Patterns<br>12. Similar to the above section, the red flags below illustrate how the misuse of VAs for ML/TF purposes could be identified through irregular, unusual, or uncommon patterns of transactions.…


- `fatf-va-redflags-2020:p7:3` — Red Flag Indicators > Red Flag Indicators Related to Transactions<br>11. While VAs are still not widely used by the public, their use has caught on among criminals. The use of VAs for ML purposes first emerged over a decade ago, but VAs are becoming increasingly mainstream for criminal activity more broadly. This set of indicators demonstrates how red flags traditionally associated with transactions involving more conventional means of payment remain relevant to de…


- `fatf-va-redflags-2020:p12:1` — Red Flag Indicators > Red Flag Indicators Related to Anonymity<br>• A large number of seemingly unrelated VA wallets controlled from the same IP-address (or MAC-address), which may involve the use of shell wallets registered to different users to conceal their relation to each other. • Use of VAs whose design is not adequately documented, or that are linked to possible fraud or other tools aimed at implementing fraudulent schemes, such as Ponzi schemes. • Receiv…


- `fatf-va-redflags-2020:p6:3` — Issues to note when reading this Report<br>7. These indicators are specific to the nature of VAs and their associated financial activities, and are by no means exhaustive. Suspicious activities involving the use of VAs may also share similar traits with ML/TF activities involving the use of fiat currency, or other kinds of assets. Reporting entities should therefore consider the risks posed by their customers, products, and operations, as …


- `fatf-va-redflags-2020:p14:2` — Red Flag Indicators > Red Flag Indicators about Senders or Recipients<br>14. This set of indicators is relevant to the profile and unusual behaviour of either the sender or the recipient of the illicit transactions.…


</details>


---

## q06 · va_red_flags · analyst

**Which indicators relate to anonymity-enhanced cryptocurrencies or privacy coins?**


**Attendu** `fatf-va-redflags-2020:p11:2` — Red Flag Indicators > Red Flag Indicators Related to Anonymity

> 13. This set of indicators draws from the inherent characteristics and vulnerabilities associated with the underlying technology of VAs. The various technological features below increase anonymity and add hurdles to the detection of criminal activity by LEAs. These factors make VAs attractive to criminals looking to disguise or store their funds. Nevertheless, the mere presence of these features in an activity does not automatically suggest an illicit transaction. For example, the use of a hardware or paper wallet may be legitimate as a way to secure VAs against thefts. Again, the presence of these indicators should be considered in the context of other characteristics about the customer and relationship, or a logical business explanation. • Transactions by a customer involving more than one type of VA, despite additional transaction fees, and especially those VAs that provide higher anonymity, such as anonymity-enhanced cryptocurrency (AEC) or privacy coins. • Moving a VA that operates on a public, transparent blockchain, such as Bitcoin, to a centralised exchange and then immediately trading it for an AEC or privacy coin. • Customers that operate as an unregistered/unlicensed VASP on peer-to-peer (P2P) exchange websites, particularly when there are concerns that the customers handle huge amount of VA transfers on its customer’s behalf, and charge higher fees to its customer than transmission services offered by other exchanges. Use of bank accounts to facilitate these P2P transactions. • Abnormal transactional activity (level and volume) of VAs cashed out at exchanges from P2P platform-associated wallets with no logical business explanation.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-rba-2021:p9:2` — PART ONE: INTRODUCTION > Background<br>3. The 2015 VC Guidance focuses on the points where virtual currency activities intersect with and provide gateways to and from (i.e., the on and off ramps to) the traditional regulated financial system, in particular convertible virtual currency exchangers. In recent years, however, the virtual asset space has evolved to include a range of new products and services, business models, and activitie…


- `eu-amlr-2024-1624:rct160:1` — Recitals<br>(160) The anonymity of crypto-assets exposes them to risks of misuse for criminal purposes. Anonymous crypto-asset accounts, as well as other anonymising instruments, do not allow the traceability of crypto-asset transfers, and make it difficult to identify linked transactions that might raise suspicion or to apply an adequate level of customer due diligence. In order to ensure effective applicati…


- `fatf-va-redflags-2020:p3:1` — Acronyms 2 Introduction 3 Methodology and sources used in drawing up the list of red flag indicators 4 Issues to note when reading this Report 4<br>Red Flag Indicators Related to Transactions Red Flag Indicators Related to Transaction Patterns Red Flag Indicators Related to Anonymity Red Flag Indicators about Senders or Recipients Red Flag Indicators in the Source of Funds or Wealth Red Flag Indicators Related to Geographical Risks 17…


- `fatf-va-rba-2021:p5:1` — Acronyms<br>AEC Anonymity-Enhanced Cryptocurrency AML Anti-Money Laundering CDD Customer Due Diligence CFT Countering the Financing of Terrorism CPF Counter-proliferation financing DApp Decentralised or distributed application DeFi Decentralised finance DNFBP Designated Non-Financial Business and Profession EDD Enhanced due diligence ICO Initial Coin Offering FI Financial institution FIU Financial intelligenc…


- `fatf-va-redflags-2020:p14:2` — Red Flag Indicators > Red Flag Indicators about Senders or Recipients<br>14. This set of indicators is relevant to the profile and unusual behaviour of either the sender or the recipient of the illicit transactions.…


</details>


---

## q07 · va_red_flags · behaviour

**Virtual assets are received from or sent to wallet addresses associated with darknet marketplaces or other illicit websites.**


_Note : Added after draft error analysis (seen in system output): fatf-pml-2018:p27:1_


**Attendu** `fatf-va-redflags-2020:p11:3` — Red Flag Indicators > Red Flag Indicators Related to Anonymity

> Use of bank accounts to facilitate these P2P transactions. • Abnormal transactional activity (level and volume) of VAs cashed out at exchanges from P2P platform-associated wallets with no logical business explanation. • VAs transferred to or from wallets that show previous patterns of activity associated with the use of VASPs that operate mixing or tumbling services or P2P platforms. • Transactions making use of mixing and tumbling services, suggesting an intent to obscure the flow of illicit funds between known wallet addresses and darknet marketplaces. • Funds deposited or withdrawn from a VA address or wallet with direct and indirect exposure links to known suspicious sources, including darknet marketplaces, mixing/tumbling services, questionable gambling sites, illegal activities (e.g. ransomware) and/or theft reports. • The use of decentralised/unhosted, hardware or paper wallets to transport VAs across borders. • Users entering the VASP platform having registered their Internet domain names through proxies or using domain name registrars (DNS) that suppress or redact the owners of the domain names. • Users entering the VASP platform using an IP address associated with a darknet or other similar software that allows anonymous communication, including encrypted emails and VPNs. Transactions between partners using various anonymous encrypted communication means (e.g. forums, chats, mobile applications, online games, etc.) instead of a VASP. • A large number of seemingly unrelated VA wallets controlled from the same IP-address (or MAC-address), which may involve the use of shell wallets registered to different users to conceal their relation to each other.


**Attendu** `fatf-va-redflags-2020:p17:2` — Red Flag Indicators > Red Flag Indicators in the Source of Funds or Wealth

> 15. As demonstrated by cases submitted by jurisdictions, the misuse of VAs often relates to criminal activities, such as illicit trafficking in narcotics and psychotropic substances, fraud, theft and extortion (including cyber-enabled crimes). Below are common red flags related to the source of funds or wealth linked to such criminal activities: • Transacting with VA addresses or bank cards that are connected to known fraud, extortion, or ransomware schemes, sanctioned addresses, darknet marketplaces, or other illicit websites. • VA transactions originating from or destined to online gambling services. • The use of one or multiple credit and/or debit cards that are linked to a VA wallet to withdraw large amounts of fiat currency (crypto-to-plastic), or funds for purchasing VAs are sourced from cash deposits into credit cards. • Deposits into an account or a VA address are significantly higher than ordinary with an unknown source of funds, followed by conversion to fiat currency, which may indicate theft of funds. • Lack of transparency or insufficient information on the origin and owners of the funds, such as those involving the use of shell companies or those funds placed in an Initial Coin Offering (ICO) where personal data of investors may not be available or incoming transactions from online payments system through credit/pre-paid cards followed by instant withdrawal. • A customer’s funds which are sourced directly from third-party mixing services or wallet tumblers. • Bulk of a customer’s source of wealth is derived from investments in VAs, ICOs, or fraudulent ICOs, etc.


**Attendu** `fatf-pml-2018:p27:1` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Digital Money and Virtual Currency Networks

> PMLs also arrange schemes that allow criminals to cash out proceeds generated in virtual currency via online illicit markets (e.g. Dark Web drug-trafficking marketplaces). In many cases, payments for illicit drugs purchased online are transferred to e-wallets held in fiat currency or in virtual currency (e.g. Bitcoin). Afterwards, virtual currency is transferred through a complex chain of e-wallets, which may include the use of mixers and tumblers to further enhance the anonymity of the virtual currency transactions. Funds are then sent back to the e-wallet of the OCG, and subsequently transferred to bank cards and withdrawn in cash. Financial instruments are issued under the names of money mules (usually students who obtain a bank card and then sell the bank card to criminals for a fee, knowing nothing about its subsequent usage and associated criminal activities). Money mules employed by the PML conduct ATM withdrawals in a coordinated manner, and then give the money to members of the client OCGs. There are cases when the same financial scheme and the network of individuals worked for the benefit of multiple OCGs operating on the Dark Web. These persons then re-distributed funds to the respective OCGs. Box 6. Laundering Proceeds from Dark Web Drug Stores The Russian Ministry of Internal Affairs and FIU conducted an investigation into OCGs that sold drugs via the Dark Web. Customers could choose two ways to pay and transfer funds for their order either by an indicated e-wallet, held in fiat currency, or to a Bitcoin address. The majority of clients preferred using ewallets held in fiat currency, instead of Bitcoins.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-rba-2021:p21:3` — PART TWO: SCOPE OF FATF STANDARDS > Risk factors relating to VAs and VASPs<br>For example, the 2013 National ML/TF Risk Assessment Guidance and the 2019 TF Risk Assessment Guidance. 20• UPDATED GUIDANCE: A RISK-BASED APPROACH TO VIRTUAL ASSETS AND VIRTUAL ASSET SERVICE PROVIDERS channels/platforms interact with, or are connected to fiat-based transaction channels/platforms and digital services/platforms; c.The nature and scope of the VA payment channel or system (e.g., open…


- `fatf-pml-2018:p48:2` — SECTION VI: COMPLICIT/CRIMINAL FINANCIAL SERVICE PROVIDERS AND OTHER PROFESSIONALS > Virtual Currency Payment Products and Services (VCPPS)<br>As noted in Section IV, PMLs offer a variety of services including the use of virtual currency in an attempt to anonymise those committing crimes and their illicit transactions. The use of complex, computer-based fraud schemes has led cyber criminals to create large-scale mechanisms to move the proceeds earned from these schemes. More specifically, virtual currency exchangers have been used as unl…


- `fatf-va-redflags-2020:p5:1` — Introduction<br>1. Virtual assets (VA) and related services have the potential to spur financial innovation and efficiency, but their distinct features also create new opportunities for money launderers, terrorist financiers, and other criminals to launder their proceeds or finance their illicit activities. The ability to transact across borders rapidly not only allows criminals to acquire, move, and store assets…


- `fatf-va-rba-2021:p111:1` — Glossary<br>A virtual asset is a digital representation of value that can be digitally traded, or transferred, and can be used for payment or investment purposes. Virtual assets do not include digital representations of fiat currencies, securities and other financial assets that are already covered elsewhere in the FATF Recommendations. Virtual asset service provider means any natural or legal person who is n…


- `fatf-va-redflags-2020:p13:1` — Red Flag Indicators > Case Study 5. Use of IP address associated with Darknet Marketplace – Alpha Bay<br>AlphaBay, the largest criminal darknet market dismantled by authorities in 2017, was used by hundreds of thousands of people to buy and sell illegal drugs, stolen and fraudulent identification documents and access devices, counterfeit goods, malware and other computer hacking tools, firearms, and toxic chemicals over a two-year span. The site operated as a hidden service on the TOR network to conc…


</details>


---

## q08 · va_red_flags · analyst

**What irregularities observed during account creation can indicate money laundering in virtual assets?**


**Attendu** `fatf-va-redflags-2020:p14:3` — Red Flag Indicators about Senders or Recipients > Irregularities observed during account creation

> • Creating separate accounts under different names to circumvent restrictions on trading or withdrawal limits imposed by VASPs. • Transactions initiated from non-trusted IP addresses, IP addresses from sanctioned jurisdictions, or IP addresses previously flagged as suspicious. • Trying to open an account frequently within the same VASP from the same IP address. • Regarding merchants/corporate users, their Internet domain registrations are in a different jurisdiction than their jurisdiction of establishment or in a jurisdiction with a weak process for domain registration.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `eu-tfr-2023-1113:rct4:1` — Recitals<br>(4) Flows of illicit money through transfers of funds and virtual assets can damage the integrity, stability and reputation of the financial sector, and threaten the internal market of the Union as well as international development. Money laundering, terrorist financing and organised crime remain significant problems which should be addressed at Union level. The soundness, integrity and stability …


- `eu-tfr-2023-1113:rct8:1` — Recitals<br>(8) Their global reach, the speed at which transactions can be carried out and the possible anonymity offered by their transfer make virtual assets particularly susceptible to criminal misuse, including in cross-border situations. In order to effectively address the risks posed by the misuse of virtual assets for money laundering and terrorist financing purposes, the Union should promote the appli…


- `fatf-va-redflags-2020:p17:1` — Red Flag Indicators > Other unusual behaviour<br>• A customer frequently changes his or her identification information, including email addresses, IP addresses, or financial information, which may also indicate account takeover against a customer. • A customer tries to enter into one or more VASPs from different IP addresses frequently over the course of a day. • Use of language in VA message fields indicative of the transactions being conducted…


- `fatf-va-redflags-2020:p22:1` — References<br>FATF (June 2014), FATF Report Virtual Currencies Key Definitions and Potential AML/CFT Risks FATF (June 2019), FATF Guidance for a Risk-Based Approach to Virtual Assets and Virtual Asset Service Providers FATF (June 2020), 12-month Review of Revised FATF Standards – Virtual Assets and VASPs Reports restricted to FATF Members FATF (June 2016), Confidential FATF Report on Detecting Terrorist Financi…


- `fatf-va-redflags-2020:p9:4` — Red Flag Indicators > Case Study 3. Initial deposit inconsistent with customer profile<br>The presence of the following suspicious indicators prompted an FI (bank) to file an STR with authorities, leading to an ML investigation: • transactions inconsistent with the profile of the account holder – in the first two days after a personal account had been created for a young individual, the account received deposits of a commercial nature from different legal persons in large amounts; • tr…


</details>


---

## q09 · va_red_flags · analyst

**What are the red flags that a virtual asset customer may be a money mule or a scam victim?**


**Attendu** `fatf-va-redflags-2020:p16:1` — Red Flag Indicators > Profile of potential money mule or scam victims

> • Sender does not appear to be familiar with VA technology or online custodial wallet solutions. Such persons could be money mules recruited by professional money launderers, or scam victims turned mules who are deceived into transferring illicit proceeds without knowledge of their origins. • A customer significantly older than the average age of platform users opens an account and engages in large numbers of transactions, suggesting their potential role as a VA money mule or a victim of elder financial exploitation. • A customer being a financially vulnerable person, who is often used by drug dealers to assist them in their trafficking business. • Customer purchases large amounts of VA not substantiated by available wealth or consistent with his or her historical financial profile, which may indicate money laundering, a money mule, or a scam victim.


**Attendu** `fatf-va-redflags-2020:p16:2` — Red Flag Indicators > Case Study 10. Scam victims turned mules

> In these investment scams, foreign nationals contacted pensioners and generally older persons by direct phone calls, emails, or through social media, and offered them investment opportunities in Bitcoin or other VAs with the promise to generate huge profits due to rising popularity in VAs and their increase in price. The initial investment in small amounts (in many cases no more than EUR 250) was made from the victims’ bank account, credit card or via other means to various payment services and then ending up in the hands of the criminals. Alternatively, victims were instructed to exchange fiat currency to Bitcoin using a VA ATM and send the funds to an address specified by the criminals. Victims were technologically not very adept and did not generally understand the VA technology or what they were really investing in. Criminals also asked victims to install a remote desktop application on their device so that the criminals could help transfer the funds correctly to specific accounts. This compromised the victims’ devices so that the criminals could conduct unauthorised money transfers without the victim being aware of it until he/she noticed money missing from the account. In some cases, criminals also fabricated articles claiming that famous celebrities or wealthy businesspeople or newscasters were promoting VA investments, thereby giving victims a sense of trust and legitimacy to the “investments”. Source: Finland


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-redflags-2020:p17:2` — Red Flag Indicators > Red Flag Indicators in the Source of Funds or Wealth<br>15. As demonstrated by cases submitted by jurisdictions, the misuse of VAs often relates to criminal activities, such as illicit trafficking in narcotics and psychotropic substances, fraud, theft and extortion (including cyber-enabled crimes). Below are common red flags related to the source of funds or wealth linked to such criminal activities: • Transacting with VA addresses or bank cards that a…


- `fatf-va-redflags-2020:p9:4` — Red Flag Indicators > Case Study 3. Initial deposit inconsistent with customer profile<br>The presence of the following suspicious indicators prompted an FI (bank) to file an STR with authorities, leading to an ML investigation: • transactions inconsistent with the profile of the account holder – in the first two days after a personal account had been created for a young individual, the account received deposits of a commercial nature from different legal persons in large amounts; • tr…


- `fatf-va-update-2025:p22:1` — Introduction > SECTION TWO: ML/TF/PF Risks<br>One industry participant estimated that there was approximately $51 billion in illicit on-chain activity relating to fraud and scams in 2024. It was noted that there is a significant growth in the professionalisation of scammers, including through the establishment of scam-as-a-service activity. One participant also highlighted the continued rise of investment and romance scams (in particular inve…


- `fatf-va-redflags-2020:p17:1` — Red Flag Indicators > Other unusual behaviour<br>• A customer frequently changes his or her identification information, including email addresses, IP addresses, or financial information, which may also indicate account takeover against a customer. • A customer tries to enter into one or more VASPs from different IP addresses frequently over the course of a day. • Use of language in VA message fields indicative of the transactions being conducted…


- `fatf-va-redflags-2020:p12:1` — Red Flag Indicators > Red Flag Indicators Related to Anonymity<br>• A large number of seemingly unrelated VA wallets controlled from the same IP-address (or MAC-address), which may involve the use of shell wallets registered to different users to conceal their relation to each other. • Use of VAs whose design is not adequately documented, or that are linked to possible fraud or other tools aimed at implementing fraudulent schemes, such as Ponzi schemes. • Receiv…


</details>


---

## q10 · va_red_flags · behaviour

**The funds come from criminal sources such as ransomware, fraud, gambling or sanctioned entities.**


**Attendu** `fatf-va-redflags-2020:p17:2` — Red Flag Indicators > Red Flag Indicators in the Source of Funds or Wealth

> 15. As demonstrated by cases submitted by jurisdictions, the misuse of VAs often relates to criminal activities, such as illicit trafficking in narcotics and psychotropic substances, fraud, theft and extortion (including cyber-enabled crimes). Below are common red flags related to the source of funds or wealth linked to such criminal activities: • Transacting with VA addresses or bank cards that are connected to known fraud, extortion, or ransomware schemes, sanctioned addresses, darknet marketplaces, or other illicit websites. • VA transactions originating from or destined to online gambling services. • The use of one or multiple credit and/or debit cards that are linked to a VA wallet to withdraw large amounts of fiat currency (crypto-to-plastic), or funds for purchasing VAs are sourced from cash deposits into credit cards. • Deposits into an account or a VA address are significantly higher than ordinary with an unknown source of funds, followed by conversion to fiat currency, which may indicate theft of funds. • Lack of transparency or insufficient information on the origin and owners of the funds, such as those involving the use of shell companies or those funds placed in an Initial Coin Offering (ICO) where personal data of investors may not be available or incoming transactions from online payments system through credit/pre-paid cards followed by instant withdrawal. • A customer’s funds which are sourced directly from third-party mixing services or wallet tumblers. • Bulk of a customer’s source of wealth is derived from investments in VAs, ICOs, or fraudulent ICOs, etc.


**Attendu** `fatf-va-redflags-2020:p11:3` — Red Flag Indicators > Red Flag Indicators Related to Anonymity

> Use of bank accounts to facilitate these P2P transactions. • Abnormal transactional activity (level and volume) of VAs cashed out at exchanges from P2P platform-associated wallets with no logical business explanation. • VAs transferred to or from wallets that show previous patterns of activity associated with the use of VASPs that operate mixing or tumbling services or P2P platforms. • Transactions making use of mixing and tumbling services, suggesting an intent to obscure the flow of illicit funds between known wallet addresses and darknet marketplaces. • Funds deposited or withdrawn from a VA address or wallet with direct and indirect exposure links to known suspicious sources, including darknet marketplaces, mixing/tumbling services, questionable gambling sites, illegal activities (e.g. ransomware) and/or theft reports. • The use of decentralised/unhosted, hardware or paper wallets to transport VAs across borders. • Users entering the VASP platform having registered their Internet domain names through proxies or using domain name registrars (DNS) that suppress or redact the owners of the domain names. • Users entering the VASP platform using an IP address associated with a darknet or other similar software that allows anonymous communication, including encrypted emails and VPNs. Transactions between partners using various anonymous encrypted communication means (e.g. forums, chats, mobile applications, online games, etc.) instead of a VASP. • A large number of seemingly unrelated VA wallets controlled from the same IP-address (or MAC-address), which may involve the use of shell wallets registered to different users to conceal their relation to each other.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-rba-2021:p14:1` — PART ONE: INTRODUCTION > Scope of the Guidance<br>12• UPDATED GUIDANCE: A RISK-BASED APPROACH TO VIRTUAL ASSETS AND VIRTUAL ASSET SERVICE PROVIDERS that VAs are becoming increasingly mainstream for criminal activity more broadly. The majority of VA-related offences highlighted in the report focused on predicate or ML offences, but, criminals also made use of VAs to evade financial sanctions and to raise funds to support terrorism. The types of of…


- `fatf-va-update-2025:p22:1` — Introduction > SECTION TWO: ML/TF/PF Risks<br>One industry participant estimated that there was approximately $51 billion in illicit on-chain activity relating to fraud and scams in 2024. It was noted that there is a significant growth in the professionalisation of scammers, including through the establishment of scam-as-a-service activity. One participant also highlighted the continued rise of investment and romance scams (in particular inve…


- `fatf-va-redflags-2020:p6:2` — Methodology and sources used in drawing up the list of red flag indicators > Trends in use of VAs for ML/TF purposes<br>The majority of VA-related offences focused on predicate or ML offences. Notwithstanding, criminals did make use of VAs to evade financial sanctions and to raise funds to support terrorism. The types of offences reported by jurisdictions include ML, the sale of controlled substances and other illegal items (including firearms), fraud, tax evasion, computer crimes (e.g. cyberattacks resulting in th…


- `fatf-pml-2018:p20:1` — SECTION III: SPECIALISED SERVICES AND BUSINESS MODELS > Stage 1: Criminal proceeds are transferred to, or collected by, PMLs<br>In the first stage, funds are transferred, physically or electronically, to PMLs or to entities operating on their behalf. The precise manner of introduction of the funds into the ML scheme varies depending on the types of predicate offence(s) and the form in which criminal proceeds were generated (e.g. cash, bank funds, virtual currency, etc.): Cash: When illicit proceeds are introduced as curren…


- `fatf-va-rba-2021:p102:1` — PART FIVE: COUNTRY EXAMPLES OF RISK-BASED APPROACH TO VIRTUAL ASSETS AND VIRTUAL ASSET SERVICE PROVIDERS > United States<br>FinCEN also collects other information, such as foreign bank account, currency and monetary instrument, and currency transaction reports—all of which could contain investigative leads and evidence necessary to deter and prosecute criminal activity associated with digital assets. 346.U.S. departments and agencies have taken strong civil and criminal enforcement actions in both administrative procee…


</details>


---

## q11 · va_red_flags · analyst

**What geographical risk indicators exist for virtual asset transfers?**


**Attendu** `fatf-va-redflags-2020:p19:1` — Red Flag Indicators > Red Flag Indicators Related to Geographical Risks

> 16. This set of indicators emphasises how criminals, when moving their illicit funds, have taken advantage of the varying stages of implementation by jurisdictions on the revised FATF Standards on VAs and VASPs. Based on cases reported by jurisdictions, criminals have exploited the gaps in AML/CFT regimes on VAs and VASPs by moving their illicit funds to VASPs domiciled or operated in jurisdictions with non-existent or minimal AML/CFT regulations on VAs and VASPs. These jurisdictions may not have a registration/licensing regime, or have not extended STR requirements to cover VAs and VASPs, or may not have otherwise introduced the full spectrum of preventive measures as required by the FATF Standards. While this report does not seek to identify a list of “high risk” jurisdictions, reporting entities are invited to take into account the following indictors when considering geographical risks. These risks are associated with source, destination, and transit jurisdictions of a transaction. They are also relevant to risks associated with the originator of a transaction and the beneficiary of funds that may be linked to a high-risk jurisdiction. In addition, they may be applicable to the customer’s nationality, residence, or place of business. • Customer’s funds originate from, or are sent to, an exchange that is not registered in the jurisdiction where either the customer or exchange is located. • Customer utilises a VA exchange or foreign-located MVTS in a high-risk jurisdiction lacking, or known to have inadequate, AML/CFT regulations for VA entities, including inadequate CDD or KYC measures.


**Attendu** `fatf-va-redflags-2020:p19:2` — Red Flag Indicators > Red Flag Indicators Related to Geographical Risks

> • Customer utilises a VA exchange or foreign-located MVTS in a high-risk jurisdiction lacking, or known to have inadequate, AML/CFT regulations for VA entities, including inadequate CDD or KYC measures. • Customer sends funds to VASPs operating in jurisdictions that have no VA regulation, or have not implemented AML/CFT controls. • Customer sets up offices in or moves offices to jurisdictions that have no regulation or have not implemented regulations governing VAs, or sets up new offices in jurisdictions where there is no clear business rationale to do so.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-rba-2021:p51:3` — Application of the Recommendations in the Context of VAs and VASPs > Preventive Measures<br>Countries may request VASPs to identify low risk, one-off VA transfers where the VASPs are able to accept the residual risk to inform the country’s approach to occasional transactions in the VA space. 153.As described in the Interpretive Note to Recommendation 10 (INR. 10), there are circumstances where the ML/TF risk is higher and where enhanced CDD measures must be taken. In the context of VA-re…


- `fatf-va-redflags-2020:p22:1` — References<br>FATF (June 2014), FATF Report Virtual Currencies Key Definitions and Potential AML/CFT Risks FATF (June 2019), FATF Guidance for a Risk-Based Approach to Virtual Assets and Virtual Asset Service Providers FATF (June 2020), 12-month Review of Revised FATF Standards – Virtual Assets and VASPs Reports restricted to FATF Members FATF (June 2016), Confidential FATF Report on Detecting Terrorist Financi…


- `fatf-va-rba-2021:p94:2` — PART FIVE: COUNTRY EXAMPLES OF RISK-BASED APPROACH TO VIRTUAL ASSETS AND VIRTUAL ASSET SERVICE PROVIDERS > Japan<br>g.whether blockchain analysis tools are used for transaction monitoring and/or risk analysis purposes; h.the type of VAs offered to the VASP’s customers; i.the number of customer identified for its usage history of mixers and/or tumblers; j.the percentage of hot wallet vs. cold wallet usage allocation; k.whether or not the VASP accepts corporate clients as customers (number of accounts, transactio…


- `fatf-va-rba-2021:p90:1` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > STR reporting and tipping-off<br>Where their customer does not answer, it may trigger concerns for a VASP on their customer being unable to reasonably explain the soundness of its transaction and lead the VASP to consider the filing of a STR on their customer. A request for information could be followed by a reassessment of the customer’s attributes and risk profile when necessary. 304.Further information on red-flag indicators f…


- `fatf-va-rba-2021:p24:2` — FATF Definitions and Features of the VASP Sector Relevant for AML/CFT > What is a virtual asset?<br>47. The definition of VA is meant to be interpreted broadly, with jurisdictions relying on the fundamental concepts contained in it to take a functional approach that can accommodate technological advancements and innovative business models. In line with the overall ethos of the FATF Recommendations, these definitions aim for technology neutrality. That is, they should be applied based on the basi…


</details>


---

## q12 · va_red_flags · behaviour

**A new user makes a large initial deposit that is inconsistent with their known profile and quickly moves the funds out.**


**Attendu** `fatf-va-redflags-2020:p9:3` — Red Flag Indicators Related To Transaction Patterns > Transactions concerning new users

> • Conducting a large initial deposit to open a new relationship with a VASP, while the amount funded is inconsistent with the customer profile. • Conducting a large initial deposit to open a new relationship with a VASP and funding the entire deposit the first day it is opened, and that the customer starts to trade the total amount or a large portion of the amount on that same day or the day after, or if the customer withdraws the whole amount the day after. As most VAs have a transactional limit for deposits, laundering in large amounts could also be done through over-the-counter-trading. • A new user attempts to trade the entire balance of VAs, or withdraws the VAs and attempts to send the entire balance off the platform.


**Attendu** `fatf-va-redflags-2020:p9:4` — Red Flag Indicators > Case Study 3. Initial deposit inconsistent with customer profile

> The presence of the following suspicious indicators prompted an FI (bank) to file an STR with authorities, leading to an ML investigation: • transactions inconsistent with the profile of the account holder – in the first two days after a personal account had been created for a young individual, the account received deposits of a commercial nature from different legal persons in large amounts; • transaction patterns – the deposited funds were immediately transferred to accounts of several VASPs (in one day) for VA purchase (Bitcoin); • customer profile – one of the ordering parties was known to the bank as a subject in a fraud case. The bank also provided IP addresses used for internet banking services to the authorities. Based on an investigation, the personal account holder appeared to be a money mule recruited by criminals on a social media platform to help receive claimed payments for goods sold online. However, such funds appeared to have been deposited by other victim companies and were not payments for goods. The deposited funds were immediately transferred out from the personal bank account via several divided payments to another account held by a joint-stock company in Czech Republic, and were exchanged to VA (Bitcoin) held in several local VASPs. These VASPs were then immediately withdrawn from the account. In addition to filing an STR, the bank also suspended the suspicious transfers, which made subsequent seizure of funds possible. The local VASP also noticed irregularities in the funds received and provided useful information to aid the investigation. The information included: circumstances where the VAs were purchased; transaction and other CDD information such as wallet address, copy of misused identification document for the purchase, and name of the alleged buyer. These allowed authorities to request additional information from the banks (e.g. bank statements). Source: Czech Republic


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `eu-tfr-2023-1113:rct30:1` — Recitals<br>(30) Compared to transfers of funds, transfers of crypto-assets can be carried out across multiple jurisdictions at a larger scale and higher speed due to their global reach and technological characteristics. In addition to the pseudo-anonymity of crypto-assets, those features of transfers of crypto-assets offer criminals the opportunity to carry out at high speed large illicit transfers while cir…


- `fatf-va-redflags-2020:p15:2` — Red Flag Indicators > Profile<br>• A customer provides identification or account credentials (e.g. a non-standard IP address, or flash cookies) shared by another account. • Discrepancies arise between IP addresses associated with the customer’s profile and the IP addresses from which transactions are being initiated. • A customer’s VA address appears on public forums associated with illegal activity. • A customer is known via pub…


- `fatf-va-rba-2021:p18:1` — PART TWO: SCOPE OF FATF STANDARDS > Initial Risk Assessment<br>These factors in VA financial activities or operations may indicate higher ML/TF risks, and thus may require appropriate risk mitigating measures to identify or combat relevant illicit activities such as the use of strong digital identity solutions. Similarly, VA products or services that facilitate pseudonymous or anonymityenhanced transactions also pose higher ML/TF risks, particularly if they i…


- `fatf-va-redflags-2020:p15:3` — Red Flag Indicators > Case Study 9. Customer profile does not match with regular high-value VA trading<br>A VASP (exchanger) and an FI (payment institute) filed STRs with the FIU concerning a high value of VA trading that began when the account at the exchanger was opened. Specifically, the account holder had been carrying out various VA buying and selling transactions for over EUR 180 000 – which did not match the profile of the account holder (including occupation and salary). Analysis found that th…


- `fatf-va-redflags-2020:p16:1` — Red Flag Indicators > Profile of potential money mule or scam victims<br>• Sender does not appear to be familiar with VA technology or online custodial wallet solutions. Such persons could be money mules recruited by professional money launderers, or scam victims turned mules who are deceived into transferring illicit proceeds without knowledge of their origins. • A customer significantly older than the average age of platform users opens an account and engages in larg…


</details>


---

## q13 · va_red_flags · analyst

**What happened in the Helix case study?**


**Attendu** `fatf-va-redflags-2020:p13:2` — Red Flag Indicators > Case Study 6. Use of mixing and tumbling – Helix

> A darknet-based VASP, Helix, provided a mixing or tumbling service that helped customers conceal the source or owners of VAs for a fee over a three-year period. Helix allegedly transferred over 350,000 Bitcoin, with a value at the time of transmission of over USD 300 million. The operator specifically advertised the service as a way to conceal transactions on the darknet from law enforcement. In February 2020, criminal charges including ML conspiracy and operating an unlicensed money transmitting business were brought against an individual who operated Helix. Helix partnered with the darknet marketplace AlphaBay until AlphaBay’s seizure by law enforcement in 2017. Source: United States


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-redflags-2020:p16:2` — Red Flag Indicators > Case Study 10. Scam victims turned mules<br>In these investment scams, foreign nationals contacted pensioners and generally older persons by direct phone calls, emails, or through social media, and offered them investment opportunities in Bitcoin or other VAs with the promise to generate huge profits due to rising popularity in VAs and their increase in price. The initial investment in small amounts (in many cases no more than EUR 250) was …


- `fatf-va-redflags-2020:p9:4` — Red Flag Indicators > Case Study 3. Initial deposit inconsistent with customer profile<br>The presence of the following suspicious indicators prompted an FI (bank) to file an STR with authorities, leading to an ML investigation: • transactions inconsistent with the profile of the account holder – in the first two days after a personal account had been created for a young individual, the account received deposits of a commercial nature from different legal persons in large amounts; • tr…


- `fatf-va-redflags-2020:p15:1` — Red Flag Indicators > Case Study 8. Customer refusing to provide information on source of funds<br>An FI (bank) filed an STR concerning an account of a local company that held funds generated by the sale of coupons that can be traded with a product (bioplastics in this case). The funds were deposited by both natural and legal persons, with some originally in VAs. Despite further inquiries by the bank, representatives of the account holder did not provide information on the origins of the funds.…


- `fatf-va-redflags-2020:p14:1` — Red Flag Indicators > Case Study 7. Use of decentralised wallet<br>This case demonstrates how criminals make use of decentralised wallet to obfuscate the source of illicit funds generated from illicit drug trafficking activities. In this case, criminals conducted a large quantity of drug sales on the Internet and sought payment not only in fiat currency but also in the form of VAs (Bitcoin, EX-codes, EXMO-cheques). Illicit funds received in fiat currency were con…


- `fatf-va-redflags-2020:p8:1` — Red Flag Indicators > Case Study 1. Multiple immediate transfers of large amount of VAs to overseas VASPs<br>A local VASP submitted STRs following suspicions concerning the purchase of large amounts of VAs by various individuals and their subsequent immediate transfers to VASPs in a foreign jurisdiction. In various instances, the individuals shared the same residential address; and most of the VA addresses were accessed from the same IP address – indicating the potential use of money mules by professiona…


</details>


---

## q14 · va_red_flags · behaviour

**Transfers are conducted repeatedly at the same regular time intervals.**


**Attendu** `fatf-va-redflags-2020:p7:4` — Red Flag Indicators Related to Transactions > Size and frequency of transactions

> • Structuring VA transactions (e.g. exchange or transfer) in small amounts, or in amounts under record-keeping or reporting thresholds, similar to structuring cash transactions. • Making multiple high-value transactions – • in short succession, such as within a 24-hour period; • in a staggered and regular pattern, with no further transactions recorded during a long period afterwards, which is particularly common in ransomware-related cases; or • to a newly created or to a previously inactive account. • Transferring VAs immediately to multiple VASPs, especially to VASPs registered or operated in another jurisdiction where – • there is no relation to where the customer lives or conducts business; or • there is non-existent or weak AML/CFT regulation. • Depositing VAs at an exchange and then often immediately – • withdrawing the VAs without additional exchange activity to other VAs, which is an unnecessary step and incurs transaction fees; • converting the VAs to multiple types of VAs, again incurring additional transaction fees, but without logical business explanation (e.g. portfolio diversification); or • withdrawing the VAs from a VASP immediately to a private wallet. This effectively turns the exchange/VASP into an ML mixer. • Accepting funds suspected as stolen or fraudulent - • depositing funds from VA addresses that have been identified as holding stolen funds, or VA addresses linked to the holders of stolen funds.


**Attendu** `fatf-va-redflags-2020:p10:1` — Red Flag Indicators > Transactions concerning all users

> • Transactions involving the use of multiple VAs, or multiple accounts, with no logical business explanation. • Making frequent transfers in a certain period of time (e.g. a day, a week, a month, etc.) to the same VA account – • by more than one person; • from the same IP address by one or more persons; or • concerning large amounts. • Incoming transactions from many unrelated wallets in relatively small amounts (accumulation of funds) with subsequent transfer to another wallet or full exchange for fiat currency. Such transactions by a number of related accumulating accounts may initially use VAs instead of fiat currency. • Conducting VA-fiat currency exchange at a potential loss (e.g. when the value of VA is fluctuating, or regardless of abnormally high commission fees as compared to industry standards, and especially when the transactions have no logical business explanation). • Converting a large amount of fiat currency into VAs, or a large amount of one type of VA into other types of VAs, with no logical business explanation.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-redflags-2020:p11:1` — Red Flag Indicators > Case Study 4. Transfers conducted in a recurrent time<br>A local FI (securities firm) filed an STR regarding unauthorised payments between the VA accounts of their broker and a foreign national. The securities firm reported the activity after it determined that the foreign national intended to make transfers totalling USD 4.8 million (two separate transactions that occurred six minutes apart on the same day), and filed an application to the broker for a…


- `fatf-va-rba-2021:p58:1` — Application of the Recommendations in the Context of VAs and VASPs > Preventive Measures<br>56• UPDATED GUIDANCE: A RISK-BASED APPROACH TO VIRTUAL ASSETS AND VIRTUAL ASSET SERVICE PROVIDERS such misuse when it occurs. At the time of drafting, the FATF termed such transfers ‘wire transfers’. In accordance with the functional approach of the FATF Recommendations, the requirements relating to wire transfers and related messages under Recommendation 16 apply to all providers of such services…


- `eu-tfr-2023-1113:rct30:1` — Recitals<br>(30) Compared to transfers of funds, transfers of crypto-assets can be carried out across multiple jurisdictions at a larger scale and higher speed due to their global reach and technological characteristics. In addition to the pseudo-anonymity of crypto-assets, those features of transfers of crypto-assets offer criminals the opportunity to carry out at high speed large illicit transfers while cir…


- `fatf-va-rba-2021:p86:2` — Wire transfers and the ‘travel rule’ > Counterparty VASP identification and due diligence<br>286.Not all VASPs are the same. They vary in size from small independent businesses to large multinational corporations. Similarly, no country’s AML/CFT regime for VASPs is exactly the same and countries are introducing their measures at different paces. Different entities within a sector will pose higher or lower risks depending on a variety of factors, including products, services, customers, ge…


- `fatf-va-redflags-2020:p8:1` — Red Flag Indicators > Case Study 1. Multiple immediate transfers of large amount of VAs to overseas VASPs<br>A local VASP submitted STRs following suspicions concerning the purchase of large amounts of VAs by various individuals and their subsequent immediate transfers to VASPs in a foreign jurisdiction. In various instances, the individuals shared the same residential address; and most of the VA addresses were accessed from the same IP address – indicating the potential use of money mules by professiona…


</details>


---

## q15 · va_red_flags · behaviour

**Virtual assets are moved through decentralised or unhosted wallets to avoid intermediaries.**


**Attendu** `fatf-va-redflags-2020:p11:3` — Red Flag Indicators > Red Flag Indicators Related to Anonymity

> Use of bank accounts to facilitate these P2P transactions. • Abnormal transactional activity (level and volume) of VAs cashed out at exchanges from P2P platform-associated wallets with no logical business explanation. • VAs transferred to or from wallets that show previous patterns of activity associated with the use of VASPs that operate mixing or tumbling services or P2P platforms. • Transactions making use of mixing and tumbling services, suggesting an intent to obscure the flow of illicit funds between known wallet addresses and darknet marketplaces. • Funds deposited or withdrawn from a VA address or wallet with direct and indirect exposure links to known suspicious sources, including darknet marketplaces, mixing/tumbling services, questionable gambling sites, illegal activities (e.g. ransomware) and/or theft reports. • The use of decentralised/unhosted, hardware or paper wallets to transport VAs across borders. • Users entering the VASP platform having registered their Internet domain names through proxies or using domain name registrars (DNS) that suppress or redact the owners of the domain names. • Users entering the VASP platform using an IP address associated with a darknet or other similar software that allows anonymous communication, including encrypted emails and VPNs. Transactions between partners using various anonymous encrypted communication means (e.g. forums, chats, mobile applications, online games, etc.) instead of a VASP. • A large number of seemingly unrelated VA wallets controlled from the same IP-address (or MAC-address), which may involve the use of shell wallets registered to different users to conceal their relation to each other.


**Attendu** `fatf-va-redflags-2020:p14:1` — Red Flag Indicators > Case Study 7. Use of decentralised wallet

> This case demonstrates how criminals make use of decentralised wallet to obfuscate the source of illicit funds generated from illicit drug trafficking activities. In this case, criminals conducted a large quantity of drug sales on the Internet and sought payment not only in fiat currency but also in the form of VAs (Bitcoin, EX-codes, EXMO-cheques). Illicit funds received in fiat currency were converted to VA with the aid of an anonymous account at an online Blockchain trading platform. Such funds, in the form of VAs, were then converted back into fiat currency via an exchanger, before being transferred back to the criminals’ personal bank card accounts. As for those illicit funds received in the form of VAs, they were first transferred to decentralised Bitcoin wallets held by the criminals concerned, before being further transferred to other Bitcoin wallets at different exchanges. This increases the difficulty of tracing and tracking the funds. Similarly, the laundered funds (in VAs) were then converted back to fiat before being credited into the criminal’s bank card accounts. The criminal was convicted and sentenced to seven years’ imprisonment and a criminal fine after trial. Source: Russian Federation


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-rba-2021:p9:2` — PART ONE: INTRODUCTION > Background<br>3. The 2015 VC Guidance focuses on the points where virtual currency activities intersect with and provide gateways to and from (i.e., the on and off ramps to) the traditional regulated financial system, in particular convertible virtual currency exchangers. In recent years, however, the virtual asset space has evolved to include a range of new products and services, business models, and activitie…


- `fatf-va-rba-2021:p98:2` — PART FIVE: COUNTRY EXAMPLES OF RISK-BASED APPROACH TO VIRTUAL ASSETS AND VIRTUAL ASSET SERVICE PROVIDERS > Switzerland<br>338.Switzerland adopted a technology-neutral approach and applied the existing AML/CFT regulatory regime to VAs and the respective VASPs from an early stage in the development of VA related activities in the market. Under this principle-based regime, all activities involving financial intermediation and related to virtual assets fall within the scope of the Anti-Money Laundering Act ("AMLA"). This…


- `fatf-va-rba-2021:p111:1` — Glossary<br>A virtual asset is a digital representation of value that can be digitally traded, or transferred, and can be used for payment or investment purposes. Virtual assets do not include digital representations of fiat currencies, securities and other financial assets that are already covered elsewhere in the FATF Recommendations. Virtual asset service provider means any natural or legal person who is n…


- `fatf-va-rba-2021:p88:2` — Wire transfers and the ‘travel rule’ > VA transfers to/from unhosted wallet<br>295.VASPs and obliged entities may undertake transfers to non-obliged entities (i.e., unhosted wallets). In such circumstances, a VASP should obtain the required originator and beneficiary information from their customer, because they cannot obtain the relevant information from another VASP. Such transfers would fall within scope of the VASP’s broader AML/CFT obligations, such as transaction monit…


- `fatf-va-rba-2021:p20:1` — PART TWO: SCOPE OF FATF STANDARDS > Peer-to-peer transactions<br>37. The FATF defines peer-to-peer’ (P2P) transactions as VA transfers conducted without the use or involvement of a VASP or other obliged entity (e.g., VA transfers between two unhosted wallets whose users are acting on their own behalf). P2P transactions are not explicitly subject to AML/CFT controls under the FATF Standards. This is because the Standards generally place obligations on intermedia…


</details>


---

## q16 · va_red_flags · analyst

**Does the presence of a red flag indicator prove that a transaction is criminal?**


**Attendu** `fatf-va-redflags-2020:p6:3` — Issues to note when reading this Report

> 7. These indicators are specific to the nature of VAs and their associated financial activities, and are by no means exhaustive. Suspicious activities involving the use of VAs may also share similar traits with ML/TF activities involving the use of fiat currency, or other kinds of assets. Reporting entities should therefore consider the risks posed by their customers, products, and operations, as well as the presence of conventional risk indicators. Red flag indicators should always be considered in context. 8. Freestanding red flags such as those listed below can be developed or combined with information from operational agencies, which can in turn be further developed through a public-private partnership, in a cyclical, evolutionary process that takes into account the unique risk and context of a jurisdiction, customer type, or the reporting entity itself. The mere presence of a red flag indicator is not necessarily a basis for a suspicion of ML or TF, but could prompt further monitoring and examination. Ultimately, a client may be able to provide an explanation to justify the red flag indicator, business or economic purposes of a transaction. 9. When evaluating potential suspicious activity, competent authorities, FIs, DNFBPs, and VASPs should be mindful that some red flag indicators might be more readily observable during general transactional monitoring, while others may be more readily observable during transaction-specific reviews. The observation of one or more of the indicators is dependent on the business lines, products, or services that an institution or VASP offers and how it interacts with its customers.


**Attendu** `fatf-va-redflags-2020:p7:1` — Issues to note when reading this Report

> The observation of one or more of the indicators is dependent on the business lines, products, or services that an institution or VASP offers and how it interacts with its customers. When one or more red flag indicators are present and with little or no indication of a legitimate economic or business purpose, the reporting entity may be more likely to develop a suspicion that ML or TF is occurring. These indicators should not be the sole determinant of whether or not an STR should be filed. Reporting entities should consider filing of an STR if they know, suspect, or have reasonable grounds that ML/TF has been committed.


**Attendu** `fatf-va-redflags-2020:p11:2` — Red Flag Indicators > Red Flag Indicators Related to Anonymity

> 13. This set of indicators draws from the inherent characteristics and vulnerabilities associated with the underlying technology of VAs. The various technological features below increase anonymity and add hurdles to the detection of criminal activity by LEAs. These factors make VAs attractive to criminals looking to disguise or store their funds. Nevertheless, the mere presence of these features in an activity does not automatically suggest an illicit transaction. For example, the use of a hardware or paper wallet may be legitimate as a way to secure VAs against thefts. Again, the presence of these indicators should be considered in the context of other characteristics about the customer and relationship, or a logical business explanation. • Transactions by a customer involving more than one type of VA, despite additional transaction fees, and especially those VAs that provide higher anonymity, such as anonymity-enhanced cryptocurrency (AEC) or privacy coins. • Moving a VA that operates on a public, transparent blockchain, such as Bitcoin, to a centralised exchange and then immediately trading it for an AEC or privacy coin. • Customers that operate as an unregistered/unlicensed VASP on peer-to-peer (P2P) exchange websites, particularly when there are concerns that the customers handle huge amount of VA transfers on its customer’s behalf, and charge higher fees to its customer than transmission services offered by other exchanges. Use of bank accounts to facilitate these P2P transactions. • Abnormal transactional activity (level and volume) of VAs cashed out at exchanges from P2P platform-associated wallets with no logical business explanation.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-redflags-2020:p7:2` — Red Flag Indicators<br>10. The following sections contain a collection of red flag indicators of suspicious VA activities or possible attempts to evade law enforcement detection, as identified through more than one hundred case studies collected since 2017 from across the FATF Global Network, literature reviews, and open source research. As previously mentioned, the existence of a single indicator does not necessarily i…


- `fatf-va-redflags-2020:p9:2` — Red Flag Indicators > Red Flag Indicators Related To Transaction Patterns<br>12. Similar to the above section, the red flags below illustrate how the misuse of VAs for ML/TF purposes could be identified through irregular, unusual, or uncommon patterns of transactions.…


- `fatf-va-rba-2021:p90:1` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > STR reporting and tipping-off<br>Where their customer does not answer, it may trigger concerns for a VASP on their customer being unable to reasonably explain the soundness of its transaction and lead the VASP to consider the filing of a STR on their customer. A request for information could be followed by a reassessment of the customer’s attributes and risk profile when necessary. 304.Further information on red-flag indicators f…


- `fatf-va-redflags-2020:p7:3` — Red Flag Indicators > Red Flag Indicators Related to Transactions<br>11. While VAs are still not widely used by the public, their use has caught on among criminals. The use of VAs for ML purposes first emerged over a decade ago, but VAs are becoming increasingly mainstream for criminal activity more broadly. This set of indicators demonstrates how red flags traditionally associated with transactions involving more conventional means of payment remain relevant to de…


- `fatf-va-redflags-2020:p17:2` — Red Flag Indicators > Red Flag Indicators in the Source of Funds or Wealth<br>15. As demonstrated by cases submitted by jurisdictions, the misuse of VAs often relates to criminal activities, such as illicit trafficking in narcotics and psychotropic substances, fraud, theft and extortion (including cyber-enabled crimes). Below are common red flags related to the source of funds or wealth linked to such criminal activities: • Transacting with VA addresses or bank cards that a…


</details>


---

## q17 · va_guidance · analyst

**What money laundering risks do peer-to-peer virtual asset transactions create?**


**Attendu** `fatf-va-rba-2021:p20:1` — PART TWO: SCOPE OF FATF STANDARDS > Peer-to-peer transactions

> 37. The FATF defines peer-to-peer’ (P2P) transactions as VA transfers conducted without the use or involvement of a VASP or other obliged entity (e.g., VA transfers between two unhosted wallets whose users are acting on their own behalf). P2P transactions are not explicitly subject to AML/CFT controls under the FATF Standards. This is because the Standards generally place obligations on intermediaries, rather than on individuals themselves (with some exceptions, such as requirements related to implementing targeted financial sanctions). 38. The FATF recognises that P2P transactions could pose specific ML/TF risks, as they can potentially be used to avoid AML/CFT controls in the FATF Standards. Where VA transfers occur on a P2P basis, there are no obliged entities involved in preventing or mitigating ML/TF risks. While P2P transactions are also used for licit activity, illicit actors can exploit the lack of obliged intermediary in P2P transactions to obscure the proceeds of crime because there is no obliged entity carrying out the core functions of the FATF Standards, such as CDD and filing suspicious transaction reports (STR). Conversely, visibility of P2P transactions on public ledgers might support financial analysis and law enforcement investigations, especially when combined with other information sources, unless there are anonymity-enhancing protocols and technologies associated with the VA. 39. The FATF's Second 12-Month Review report provides an overview of the extent to which VAs are used on a P2P basis, based on data provided by seven blockchain analytic companies.


**Attendu** `fatf-va-rba-2021:p20:2` — PART TWO: SCOPE OF FATF STANDARDS > Peer-to-peer transactions

> 39. The FATF's Second 12-Month Review report provides an overview of the extent to which VAs are used on a P2P basis, based on data provided by seven blockchain analytic companies. This report indicated that a potentially significant amount of certain VAs is transferred on a P2P basis, and the share of identified illicit transactions appears higher for P2P transactions compared with direct transactions with VASPs. However, the high level of variation in the data provided by the blockchain analytic companies means that there is no consensus on the size of the P2P sector and its associated ML/TF risk. It also reveals the challenges and limitations inherent in this kind of research with blockchain analytics, in terms of coverage, timeliness, accuracy and reliability, even if P2P transactions are recorded on public ledgers. 40. As such, these results underscore the need for countries to understand the ML/TF risks related to P2P transactions and how P2P transactions are being used in their See Recommendation 15 in Section III below for further information on VASP’s obligations regarding new technologies. Some VASPs may market themselves as P2P platforms. These are separate from P2P transactions noted here and are addressed in paragraph 93. Additionally, natural persons can be a VASP (see paragraph 58). If such a VASP is involved in a transaction, it is not a P2P transaction. See paragraphs 76-102 of the FATF’s Second 12 Month Review Report. jurisdiction on a dynamic basis, particularly when new types of VA enter the market or pre-existing VAs reach mass-adoption.


**Attendu** `fatf-va-rba-2021:p20:3` — PART TWO: SCOPE OF FATF STANDARDS > Peer-to-peer transactions

> See paragraphs 76-102 of the FATF’s Second 12 Month Review Report. jurisdiction on a dynamic basis, particularly when new types of VA enter the market or pre-existing VAs reach mass-adoption. While the FATF has not observed a distinct trend towards increased usage of P2P transactions so far, there remains the potential risk that more VA transactions will move to P2P space to avoid regulations/supervision as more jurisdictions implement the FATF Standards and regulate and supervise VASPs. If P2P transactions were to increase to the point that illicit activity was occurring to a significant degree in the VA ecosystem on a P2P basis, without interacting with VASPs or other on- and off-ramps to the traditional fiat economy, this could potentially challenge the effectiveness of implementing the FATF Standards. Therefore, ML/TF risks related to P2P transactions should be monitored in an ongoing and forward-looking manner. If countries determine P2P transactions to present higher ML/TF risks necessitating additional mitigations, they can consider the non-exhaustive list of optional measures in paragraph 105- 106 of this Guidance, on the basis of the assessed risk. 41. As part of this, countries and VASPs should seek to understand what types of P2P transactions pose higher or lower risk and understand drivers of P2P transactions and their different risk profiles. Relevant factors that could, depending on the design of the VA, potentially impact the extent to which users engage in P2P transactions include the VA’s accessibility and protocols that control the VA’s privacy, transparency, security and associated transaction fees..


**Attendu** `fatf-va-rba-2021:p88:2` — Wire transfers and the ‘travel rule’ > VA transfers to/from unhosted wallet

> 295.VASPs and obliged entities may undertake transfers to non-obliged entities (i.e., unhosted wallets). In such circumstances, a VASP should obtain the required originator and beneficiary information from their customer, because they cannot obtain the relevant information from another VASP. Such transfers would fall within scope of the VASP’s broader AML/CFT obligations, such as transaction monitoring and targeted financial sanctions compliance. 296.VASPs should be aware of the risk posed by VA transfers to/from unhosted wallets and related P2P transactions. Such transactions may be attractive to illicit actors due to anonymity, the lack of limits on portability, mobility, transaction speed, and usability. Therefore, VASPs should collect data on their unhosted wallet transfers, and monitor and assess that information as necessary to determine to what extent a transaction is within their risk appetite, and the appropriate risk-based controls to apply to such a transaction/individual customer, and to meet STR obligations (see also Recommendation 20 in Section III). Similar logic would apply in considering the risks posed by VASPs that are not yet licensed/registered and supervised for AML/CFT purposes, as they are based in a jurisdiction that has not yet implemented the FATF Standards for VAs/VASPs. 297.A VASP may choose to impose additional limitations, controls, or prohibitions on transactions with unhosted wallets in line with their risk analysis. Potential measures include:


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-rba-2021:p9:1` — PART ONE: INTRODUCTION > Background<br>1. New technologies, products, and related services have the potential to spur financial innovation and efficiency and improve financial inclusion, but they also create new opportunities for criminals and terrorists to launder their proceeds or finance their illicit activities. The risk-based approach (RBA) is central to the effective implementation of the revised Financial Action Task Force (FATF…


- `fatf-va-redflags-2020:p22:1` — References<br>FATF (June 2014), FATF Report Virtual Currencies Key Definitions and Potential AML/CFT Risks FATF (June 2019), FATF Guidance for a Risk-Based Approach to Virtual Assets and Virtual Asset Service Providers FATF (June 2020), 12-month Review of Revised FATF Standards – Virtual Assets and VASPs Reports restricted to FATF Members FATF (June 2016), Confidential FATF Report on Detecting Terrorist Financi…


- `fatf-va-rba-2021:p9:2` — PART ONE: INTRODUCTION > Background<br>3. The 2015 VC Guidance focuses on the points where virtual currency activities intersect with and provide gateways to and from (i.e., the on and off ramps to) the traditional regulated financial system, in particular convertible virtual currency exchangers. In recent years, however, the virtual asset space has evolved to include a range of new products and services, business models, and activitie…


- `fatf-va-redflags-2020:p5:1` — Introduction<br>1. Virtual assets (VA) and related services have the potential to spur financial innovation and efficiency, but their distinct features also create new opportunities for money launderers, terrorist financiers, and other criminals to launder their proceeds or finance their illicit activities. The ability to transact across borders rapidly not only allows criminals to acquire, move, and store assets…


- `eu-tfr-2023-1113:rct8:1` — Recitals<br>(8) Their global reach, the speed at which transactions can be carried out and the possible anonymity offered by their transfer make virtual assets particularly susceptible to criminal misuse, including in cross-border situations. In order to effectively address the risks posed by the misuse of virtual assets for money laundering and terrorist financing purposes, the Union should promote the appli…


</details>


---

## q18 · va_guidance · analyst

**What money laundering and terrorist financing risks do stablecoins pose?**


**Attendu** `fatf-va-rba-2021:p19:1` — PART TWO: SCOPE OF FATF STANDARDS > Box 1. Stablecoins and ML/TF risks

> Stablecoins purport to maintain a stable value relative to some reference asset or assets. As noted in the FATF’s report to G20, they share many of the same ML/TF risks as some VAs, because of their potential for anonymity, global reach and use to layer illicit funds. However, certain stablecoin projects could have greater potential for mass-adoption, which could heighten ML/TF risks. As such, while the potential for massadoption is a factor relevant to all VAs, it is a particularly relevant factor to consider in assessing the ML/TF risks of stablecoins. Mass-adoption is an important ML/TF risk factor to consider, because criminals’ ability to use a VA as a means of exchange depends to a great extent on it being freely exchangeable and liquid, which mass-adoption could facilitate. Additionally, if a VA achieves sufficient global adoption such that it is used as a medium of exchange and store of value without the use of a VASP or other obliged entities, the lack of or insufficient AML/CFT controls and compliance could heighten ML/TF risks. Stablecoins can have characteristics which could overcome factors which have held back the widespread adoption of VAs as a means of payment. By maintaining a stable value, stablecoins are designed to overcome the price volatility issues often associated with many VAs. Reduction of volatility could encourage their widespread use as a means of payment or transferring funds, particularly where they are sponsored by large technology, telecommunications or financial firms that could offer global payment arrangements.


**Attendu** `fatf-va-rba-2021:p19:2` — PART TWO: SCOPE OF FATF STANDARDS > Box 1. Stablecoins and ML/TF risks

> Reduction of volatility could encourage their widespread use as a means of payment or transferring funds, particularly where they are sponsored by large technology, telecommunications or financial firms that could offer global payment arrangements. Like VAs more broadly, the features of a stablecoin will also impact the extent to which ML/TF risks materialise. Stablecoins can be more centralised or more decentralised, both in terms of their governance and in terms of who can access the stablecoin (e.g., whether it allows unhosted wallets or not, whether the system is permissioned or permissionless) and offer related services. These design choices can have implications for ML/TF risks and the design may change over time as the stablecoin arrangement evolves. For example, central governance bodies of stablecoins will, in general, be covered by the FATF standards either as a VASP or a FI. When a similar function is provided with a degree of decentralisation, it is expected that countries will take a functional approach to identify obliged entities and will mitigate the relevant risks based on a RBA regardless of institutional design and names. See paragraphs 37-41 for further information on the ML/TF risks of peer-to-peer transactions. See paragraphs 86-90 for further information about what entities have AML/CFT obligations in a stablecoin arrangement. Further information on stablecoins, their characteristics and broader regulatory and supervisory issues is set out in the Financial Stability Board’s 2020 Regulation, Supervision and Oversight of “Global Stablecoin” Arrangements: Final Report and High-Level Recommendations. 18• UPDATED GUIDANCE:


**Attendu** `fatf-va-update-2025:p22:3` — SECTION TWO: ML/TF/PF Risks > Stablecoins

> 35. The use of stablecoins by various illicit actors, including DPRK actors, terrorist financiers, and drug traffickers, has continued to increase since the 2024 Targeted Update. Estimates suggest that a majority of all on-chain illicit activity is now transacted in stablecoins. This increase aligns with the broader trend of stablecoin adoption by VA users across various jurisdictions, with the one industry estimate reporting over $30 trillion in stablecoin volume growth between May 2024-2025. As highlighted previously, the perceived reduction in volatility, transaction efficiency with low costs, and abundant liquidity in the market that make stablecoins attractive to many consumers and businesses also draw in criminals seeking to maximise profits and reduce their costs. The increased use of stablecoins is indicative of their potential for mass adoption. As stated in previous Targeted Updates, mass adoption of stablecoins could potentially decrease the use of AML/CFT-obliged entities as stablecoins stored in unhosted wallets could potentially be used to purchase goods Overview | Visa Onchain Analytics Dashboard without being converted into fiat currency. Mass adoption of stablecoins or VAs more broadly could amplify illicit finance risks, particularly with uneven implementation of the FATF Standards for VAs/VASPs. Private sector participants noted the use of the stablecoin USDT on the Tron network by illicit actors to move funds quickly, potentially attributable to the ability to quickly and cheaply transfer funds through this method. In addition, criminals may pair stablecoins with anonymity-enhancing tools and methods, like the use mixers, bridges and cross-chain transactions.


**Attendu** `fatf-va-update-2025:p23:1` — SECTION TWO: ML/TF/PF Risks > Stablecoins

> In addition, criminals may pair stablecoins with anonymity-enhancing tools and methods, like the use mixers, bridges and cross-chain transactions. Private sector participants also reported the use of stablecoins to layering funds, using dormant accounts and transactions depositing and withdrawing stablecoins at a VASP without trading activity. 36. Participants at the April 2025 VACG noted the evolution of the stablecoin ecosystem, including the variety of stablecoin issuer models. In particular, participants discussed programmability in the smart contracts of some stablecoin issuers, allowing for freezing or blocking capabilities, as well as capabilities for stablecoin issuers to monitor activity involving their stablecoin in circulation and redemption after issuance. Participants discussed various approaches by stablecoin issuers to use freezing or blocking capabilities, noting that decision to leverage this capability often differs by issuer, and the need for any government or private sector requests to include substantive information on risk and illicit activity to support potential action. Participants also explained the use of tools to conduct real-time and backward-looking analytics to inform measures to mitigate illicit finance risks. Participants also discussed the role that intermediaries play in mitigating illicit finance risk in the stablecoin ecosystem. Participants highlighted the value of public blockchain data, while also recognising challenges with real-time attribution, managing the amount of data, the potential for increased use of anonymity-enhancing technologies, and the need to pair blockchain analysis with other strong compliance measures. 37.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-rba-2021:p19:3` — PART TWO: SCOPE OF FATF STANDARDS > Box 1. Stablecoins and ML/TF risks<br>Further information on stablecoins, their characteristics and broader regulatory and supervisory issues is set out in the Financial Stability Board’s 2020 Regulation, Supervision and Oversight of “Global Stablecoin” Arrangements: Final Report and High-Level Recommendations. 18• UPDATED GUIDANCE: A RISK-BASED APPROACH TO VIRTUAL ASSETS AND VIRTUAL ASSET SERVICE PROVIDERS In-line with their general …


- `eu-amlr-2024-1624:rct58:1` — Recitals<br>(58) The anonymity associated with certain electronic money products exposes them to money laundering and terrorist financing risks. There are however significant differences across the sector, and not all electronic money products bear the same level of risk. For example, certain low value electronic money products, such as prepaid gift cards or prepaid vouchers, might present low risks of money …


- `fatf-va-rba-2021:p76:3` — Risk-Based Approach to Supervision or Monitoring of VASPs > General Approach<br>A full range of measures should be applied taking into account the level of severity of the identified breaches in the context of unmitigated risks. Priority should be given to those deficiencies that expose the system to the greatest ML/TF risks. For further guidance on applying dissuasive, proportionate and effective sanctions, see the FATF’s Guidance on Effective Supervision and Enforcement by …


- `eu-amlr-2024-1624:rct89:1` — Recitals<br>(89) Potential external threats to the Union’s financial system do not only emanate from third countries, but can also emerge in relation to specific customer risk factors or products, services, transactions or delivery channels which are observed in relation to a specific geographical area outside the Union. There is therefore a need to identify money laundering and terrorist financing trends, ri…


- `fatf-va-update-2025:p23:2` — SECTION TWO: ML/TF/PF Risks > Stablecoins<br>37. The FATF will produce a targeted report on stablecoins in the first quarter of 2026, which will further consider risks associates with stablecoins with a view to assisting authorities to implement appropriate measures to mitigate them.…


</details>


---

## q19 · va_guidance · analyst

**What originator and beneficiary information must VASPs transmit under the travel rule?**


_Note : Added after draft error analysis (seen in system output): eu-tfr-2023-1113:rct36:1_


**Attendu** `fatf-va-rba-2021:p59:2` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > Wire transfer rules for VAs/VASPs in INR. 15-7(b)

> “Recommendation 16”: “Countries should ensure that originating VASPs obtain and hold required and accurate originator information and required beneficiary information on virtual asset transfers”. Footnote: “As defined in INR. 16, paragraph 6, or the equivalent information in a virtual asset context.”


**Attendu** `fatf-va-rba-2021:p59:4` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > Interpretive Note to Recommendation 16

> 6. Information accompanying all qualifying wire transfers should always contain: (a) the name of the originator; (b) the originator account number where such an account is used to process the transaction; (c) the originator’s address, or national identity number, or customer identification number, or date and place of birth; (d) the name of the beneficiary; and (e) the beneficiary account number where such an account is used to process the transaction. 182.For the required information, which the ordering institution must obtain and hold, this includes the: As per Figure 1, data accuracy is not required for the beneficiary VASP which receives originator information from an ordering VASP. They may assume that the data has been verified by the ordering VASP. 58• UPDATED GUIDANCE: A RISK-BASED APPROACH TO VIRTUAL ASSETS AND VIRTUAL ASSET SERVICE PROVIDERS a.originator’s name (i.e., the sending person’s accurate (i.e. verified) full name); b.originator’s account number where such an account is used to process the transaction. In the VA context, this couldmean the “wallet address” of the VA; c.originator’s physical (geographical) address, or national identity number, or customer identification number (i.e., not a transaction number) that uniquely identifies the originator to the ordering institution, or date and place of birth. For transmitting the geographical address of the originator, that means the address which has been verified for accuracy by the originator VASP as part of its KYC process (see paragraphs 148-160 on CDD);


**Attendu** `fatf-va-rba-2021:p60:1` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > Interpretive Note to Recommendation 16

> For transmitting the geographical address of the originator, that means the address which has been verified for accuracy by the originator VASP as part of its KYC process (see paragraphs 148-160 on CDD); d.beneficiary’s name (i.e., the name of the person who is identified by the originator as the receiver of the VA transfer). This is not required to be verified by the ordering institution for accuracy, but should be reviewed for the purpose of STR monitoring and sanction screening; and e.beneficiary account number where such an account is used to process the transaction. In the VA context, this could mean the “wallet address” of the VA. 183.For the required information which the beneficiary institution must obtain from the originator institution and hold, this includes the: a.originator’s name (i.e., the sending person’s name). The beneficiary institution does not need to be verify the originator’s name for accuracy, but should review it for the purpose of STR monitoring and sanction screening; b.originator’s account number where such an account is used to process the transaction. In the VA context, this could mean the “wallet address” of the VA; c.originator’s physical (geographical) address, or national identity number, or customer identification number (i.e., not a transaction number) that uniquely identifies the originator to the ordering institution, or date and place of birth; d.beneficiary’s name (i.e., the name of the person who is identified by the


**Attendu** `fatf-va-rba-2021:p61:1` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > Table 1. Data requirements for ordering and beneficiary VASPs in the travel rule

> 184.VASPs must submit the required information to the beneficiary institution, where this exists. It is vital that countries ensure that providers of VA transfers—whether VASPs or other obliged entities—transmit the required originator and beneficiary information immediately and securely. This is particularly relevant given the rapid and cross-border nature of VA transfers and in line with the objectives of Recommendation 16 (as well as the traditional requirement in Recommendation 16 for originator and beneficiary information to “accompany […] wire transfers” involving fiat currency). Where there is not a beneficiary institution, the VASP must still collect the required information (as set out below). 185.“Immediately,”— in the context of INR. 15, paragraph 7(b) and given the crossborder nature, global reach, and transaction speed of VAs—means that providers should submit the required information prior, simultaneously or concurrently with the transfer itself. See Recommendation 16 in Section IV for additional information on these issues specific to VASPs and other obliged entities. 186.“Securely”, also in the context of INR. 15, paragraph 7(b), is meant to convey that providers should transmit and store the required information in a secure manner. This is to protect the integrity and availability of the required information to facilitate record-keeping (among other requirements), facilitate the use of such information by receiving VASPs or other obliged entities and protect the information from unauthorized disclosure.


**Attendu** `fatf-va-rba-2021:p63:1` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > Table 1. Data requirements for ordering and beneficiary VASPs in the travel rule

> For VA transfers under the threshold, countries should require that VASPs collect: a.the name of the originator and the beneficiary; and b.the VA wallet address for each or a unique transaction reference number. 192.Such information does not need to be verified unless there are suspicious circumstances related to ML/TF, in which case information pertaining to the customer should be verified. Sanctions screening for VA transfers 193.Countries should require both ordering and beneficiary institutions to take freezing actions and prohibit transactions with designated persons and entities (i.e., screening and required information relating to VA transfers in order to comply with their targeted financial sanctions obligations). The ordering institution should have the required information about its customer, the originator, and the beneficiary institution should have the required information about its customer, the beneficiary, in line with the CDD requirements set forth in Recommendation 10. The ordering and beneficiary institutions should have screened their customer’s name for compliance with targeted financial sanctions obligations at the time of onboarding their respective (and upon name changes). They must then screen the names of the other party (the originator or the beneficiary) when they conduct the VA transfer (see Table 1 above). 194.Countries should require VASPs or other obliged entities to implement an effective control framework to ensure that they can comply with their targeted financial sanction obligations. This framework should take into account the nature of VA transfers.


**Attendu** `fatf-va-rba-2021:p110:1` — Annex A. Recommendation 15 and its Interpretive Note and FATF Definitions > Interpretative Note to Recommendation 15

> Supervisors should have powers to impose a range of disciplinary and financial sanctions, including the power to withdraw, restrict or suspend the VASP’s license or registration, where applicable. 6.Countries should ensure that there is a range of effective, proportionate and dissuasive sanctions, whether criminal, civil or administrative, available to deal with VASPs that fail to comply with AML/CFT requirements, in line with Recommendation 35. Sanctions should be applicable not only to VASPs, but also to their directors and senior management. 7.With respect to preventive measures, the requirements set out in Recommendations 10 to 21 apply to VASPs, subject to the following qualifications: 8.(a) R.10 – The occasional transactions designated threshold above which VASPs are required to conduct CDD is USD/EUR 1 000. 9.(b) R.16 – Countries should ensure that originating VASPs obtain and hold required and accurate originator information and required beneficiary information on virtual asset transfers, submit the above information to the beneficiary VASP or financial institution (if any) immediately and securely, and make it available on request to appropriate authorities. Countries should ensure that beneficiary VASPs obtain and hold required originator information and required and accurate beneficiary information on virtual asset transfers, and make it available on request to appropriate authorities. Other requirements of R.16 (including monitoring of the availability of information, and taking freezing action and prohibiting transactions with designated persons and entities) apply on the same basis as set out in R.16. The same obligations apply to financial institutions when sending or receiving virtual asset transfers on behalf of a customer.


**Attendu** `eu-tfr-2023-1113:art14:1` — CHAPTER III - Obligations on crypto-asset service providers > Section 1 - Obligations on the crypto-asset service provider of the originator > Article 14 - Information accompanying transfers of crypto-assets

> 1. The crypto-asset service provider of the originator shall ensure that transfers of crypto-assets are accompanied by the following information on the originator: (a) the name of the originator; (b) the originator’s distributed ledger address, in cases where a transfer of crypto-assets is registered on a network using DLT or similar technology, and the crypto-asset account number of the originator, where such an account exists and is used to process the transaction; (c) the originator’s crypto-asset account number, in cases where a transfer of crypto-assets is not registered on a network using DLT or similar technology; (d) the originator’s address, including the name of the country, official personal document number and customer identification number, or, alternatively, the originator’s date and place of birth; and (e) subject to the existence of the necessary field in the relevant message format, and where provided by the originator to its crypto-asset service provider, the current LEI or, in its absence, any other available equivalent official identifier of the originator. 2. The crypto-asset service provider of the originator shall ensure that transfers of crypto-assets are accompanied by the following information on the beneficiary: (a) the name of the beneficiary; (b) the beneficiary’s distributed ledger address, in cases where a transfer of crypto-assets is registered on a network using DLT or similar technology, and the beneficiary’s crypto-asset account number, where such an account exists and is used to process the transaction;


**Attendu** `eu-tfr-2023-1113:rct36:1` — Recitals

> (36) The crypto-asset service provider of the originator should ensure that transfers of crypto-assets are accompanied by the name of the originator, the originator’s distributed ledger address, in cases where a transfer of crypto-assets is registered on a network using DLT or similar technology, the originator’s crypto-asset account number, in cases where such an account exists and is used to process the transaction, the originator’s address including the name of the country, official personal document number and customer identification number, or, alternatively, the originator’s date and place of birth, and, subject to the existence of the necessary field in the relevant message format and where provided by the originator to its crypto-asset service provider, the current LEI or, in its absence, any other available equivalent official identifier of the originator. The information should be submitted in a secure manner and in advance of, or simultaneously or concurrently with, the transfer of crypto-assets.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-rba-2021:p88:1` — Wire transfers and the ‘travel rule’ > Submission of required information<br>293.As set forth in INR. 15, paragraph 7(b), it is vital that VASPs and other obliged entities that engage in VA transfers submit the required information in a secure manner, so as to protect the user information associated with the VA transfers against unauthorized disclosures and enable receiving entities to effectively comply with their own AML/CFT obligations, including identifying suspicious …


- `fatf-va-rba-2021:p85:1` — Wire transfers and the ‘travel rule’ > Data submission technology<br>283.These technological solutions should enable VASPs to comply with the travel rule in an effective and efficient manner and enable a VASP to carry out the following main actions: a.enable a VASP to locate counterparty VASPs for VA transfers; b.enable the submission of required and accurate originator and required beneficiary information immediately when a VA transfer is conducted on a DLT platfo…


- `fatf-va-rba-2021:p84:3` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > Wire transfers and the ‘travel rule’<br>281.Recommendation 16. As noted in Section III, providers in this space must comply with the requirements of Recommendation 16 (i.e. the ‘travel rule’). This includes the obligation to obtain, hold, and submit required originator and beneficiary information associated with VA transfers in order to identify and report suspicious transactions, take freezing actions, and prohibit transactions with de…


- `fatf-va-rba-2021:p61:2` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > Table 1. Data requirements for ordering and beneficiary VASPs in the travel rule<br>This is to protect the integrity and availability of the required information to facilitate record-keeping (among other requirements), facilitate the use of such information by receiving VASPs or other obliged entities and protect the information from unauthorized disclosure. Use of the term is not meant to impede the objectives of Recommendation 16 or Recommendation 9 although exceptions or alter…


- `fatf-va-update-2025:p18:1` — SECTIONONE: Jurisdictions’ Implementation of FATF Standards on VAs/VASPs (R.15) > Implementation of the FATF’s Travel Rule<br>19. The Travel Rule applies the FATF’s payment transparency requirements (FATF Recommendation 16) to the VA context. The Travel Rule requires VASPs and financial institutions to obtain, hold, and transmit specific originator and beneficiary information immediately and securely when transferring VAs.…


</details>


---

## q20 · va_guidance · analyst

**How should VASPs treat virtual asset transfers to or from unhosted wallets?**


**Attendu** `fatf-va-rba-2021:p88:2` — Wire transfers and the ‘travel rule’ > VA transfers to/from unhosted wallet

> 295.VASPs and obliged entities may undertake transfers to non-obliged entities (i.e., unhosted wallets). In such circumstances, a VASP should obtain the required originator and beneficiary information from their customer, because they cannot obtain the relevant information from another VASP. Such transfers would fall within scope of the VASP’s broader AML/CFT obligations, such as transaction monitoring and targeted financial sanctions compliance. 296.VASPs should be aware of the risk posed by VA transfers to/from unhosted wallets and related P2P transactions. Such transactions may be attractive to illicit actors due to anonymity, the lack of limits on portability, mobility, transaction speed, and usability. Therefore, VASPs should collect data on their unhosted wallet transfers, and monitor and assess that information as necessary to determine to what extent a transaction is within their risk appetite, and the appropriate risk-based controls to apply to such a transaction/individual customer, and to meet STR obligations (see also Recommendation 20 in Section III). Similar logic would apply in considering the risks posed by VASPs that are not yet licensed/registered and supervised for AML/CFT purposes, as they are based in a jurisdiction that has not yet implemented the FATF Standards for VAs/VASPs. 297.A VASP may choose to impose additional limitations, controls, or prohibitions on transactions with unhosted wallets in line with their risk analysis. Potential measures include:


**Attendu** `fatf-va-rba-2021:p88:3` — Wire transfers and the ‘travel rule’ > VA transfers to/from unhosted wallet

> 297.A VASP may choose to impose additional limitations, controls, or prohibitions on transactions with unhosted wallets in line with their risk analysis. Potential measures include: a. enhancing existing risk-based control framework to account for specific risks posed by transactions with unhosted wallets (e.g., accounting for specific users, patterns of observed conduct, local and regional risks, and information from regulators and law enforcement); and b. studying the feasibility of accepting transactions only from/to VASPs and other obliged entities, and/or unhosted wallets that the VASP has assessed to be reliable.


**Attendu** `fatf-va-rba-2021:p67:2` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > Figure 1. Overview of generalised counterparty VASP due diligence process

> VA transfers to/from unhosted wallets 203.The FATF recognizes that unlike traditional fiat wire transfers, not every VA transfer may involve (or be bookended by) two obliged entities, whether a VASP or other obliged entity such as a FI. In instances in which a VA transfer involves only one obliged entity on either end of the transfer (e.g., when an ordering VASP or other obliged entity sends VAs for or on behalf the originator to a beneficiary that is not a customer of a beneficiary institution but rather an individual VA user who receives the VA transfer to an unhosted wallet), countries should still ensure that the obliged entity adheres to the requirements of Recommendation 16 with respect to their customer (the originator or the beneficiary, as the case may be). 204.The FATF does not expect that VASPs and FIs, when originating a VA transfer, to submit the required information to individuals who are not obliged entities. VASPs sending or receiving a VA transfer to/from an entity that is not a VASP or other obliged entity (e.g., from an individual VA user to an unhosted wallet), should obtain the required originator and beneficiary information from their customer. Countries should require their VASPs or other obliged entities to implement mechanisms to ensure effective scrutiny of such transfers, in particular to meet their STR and sanctions implementation obligations (see the discussion of Recommendation 20 below) and, as discussed above, may choose to impose additional limitations or controls on such transfers with unhosted wallets.


**Attendu** `fatf-va-rba-2021:p58:3` — Application of the Recommendations in the Context of VAs and VASPs > Preventive Measures

> For transfers involving unhosted wallets (i.e., (c) above), the requirements of R.16 apply in a specific way, as explained below. 180.Transaction fees relating to a VA transfer are not within scope of the travel rule. Therefore, VASPs do not need to identify the recipient of the transaction fee, because the recipient is not the originator or recipient of the VA transfer itself. There may also be scenarios where technical reasons means a VASP must send a greater amount of a VA than the actual amount of VA to be transferred, with the difference automatically refunded to the ordering VASP. In such a scenario, the travel rule does “Transaction fees” means the amounts of VA that may be collected by the miner who includes the transaction in a block. It could be called by various names depending on the type of VA, such as gas or block rewards, but they are not within scope of the travel rule for the same reason. not apply to the recipient VASP in respect of the refund, as the refund forms part of the transfer by the ordering VASP. Requirements to obtain, hold and submit required and accurate originator and required beneficiary information 181.Countries should ensure that ordering institutions (whether a VASP or other obliged entity such as a FI) involved in a VA transfer, obtain and hold required and accurate originator information and required beneficiary information and submit the information to beneficiary institutions (whether a VASP or other obliged entity, such as a FI), if any.


**Attendu** `fatf-va-rba-2021:p83:2` — Customer due diligence > Ongoing CDD and monitoring

> 277.VASPs and other obliged entities should adjust the extent and depth of their monitoring in line with their institutional risk assessment and their individual customer risk profiles including the type of transactions that they allow (e.g. transactions to/from unhosted wallets). If VASPs assess the risks of transfers to/from unhosted wallets to be unacceptably high, the VASPs may consider choosing to subject such wallets to enhanced monitoring or to limit or not accept transactions with such wallets. Enhanced monitoring should be required for higherrisk situations (as described in Sections II and III) and extend beyond the immediate transaction between the VASP or its customer or counterparty. The adequacy of monitoring systems and the factors that lead VASPs and other obliged entities to adjust the level of monitoring should be reviewed regularly for continued relevance to their AML/CFT risk programme. 278.Monitoring under a RBA allows VASPs or other obliged entities to create monetary or other thresholds to determine which activities will be reviewed. Defined situations or thresholds used for this purpose should be reviewed on a regular basis to determine their adequacy for the risk levels established. VASPs and other obliged entities should document and state clearly the criteria and parameters used for customer segmentation and for the allocation of a risk level for each of the clusters of customers, where applicable. The criteria applied to decide the frequency and intensity of the monitoring of different customer (or even VA product) segments should also be transparent.


**Attendu** `eu-amld-2015-849:art19a:1` — CHAPTER II - CUSTOMER DUE DILIGENCE > SECTION 3 - Enhanced customer due diligence > Article 19a

> 1. Member States shall require crypto-asset service providers to identify and assess the risk of money laundering and terrorist financing associated with transfers of crypto-assets directed to or originating from a self-hosted address. To that end, crypto-asset service providers shall have in place internal policies, procedures and controls. Member States shall require crypto-asset service providers to apply mitigating measures commensurate with the risks identified. Those mitigating measures shall include one or more of the following: (a) taking risk-based measures to identify, and verify the identity of, the originator or beneficiary of a transfer made to or from a self-hosted address or the beneficial owner of such originator or beneficiary, including through reliance on third parties; (b) requiring additional information on the origin and destination of the transferred crypto-assets; (c) conducting enhanced ongoing monitoring of those transactions; (d) any other measure to mitigate and manage the risks of money laundering and terrorist financing as well as the risk of non-implementation and evasion of targeted financial sanctions and proliferation financing-related targeted financial sanctions. 2. By 30 December 2024, EBA shall issue guidelines to specify the measures referred to in this Article, including the criteria and means for identification and verification of the identity of the originator or beneficiary of a transfer made to or from a self-hosted address, in particular through reliance on third parties, taking into account the latest technological developments.


**Attendu** `eu-amlr-2024-1624:art40:1` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 4 - Enhanced due diligence > Article 40 - Measures to mitigate risks in relation to transactions with a self-hosted address

> 1. Crypto-asset service providers shall identify and assess the risk of money laundering and financing of terrorism associated with transfers of crypto-assets directed to or originating from a self-hosted address. To that end, crypto-asset service providers shall have in place internal policies, procedures and controls. Crypto-asset service providers shall apply mitigating measures commensurate with the risks identified. Those mitigating measures shall include one or more of the following: (a) taking risk-based measures to identify, and verify the identity of, the originator or beneficiary of a transfer made from or to a self-hosted address or beneficial owner of such originator or beneficiary, including through reliance on third parties; (b) requiring additional information on the origin and destination of the crypto-assets; (c) conducting enhanced ongoing monitoring of transactions with a self-hosted address; (d) any other measure to mitigate and manage the risks of money laundering and financing of terrorism as well as the risk of non-implementation and evasion of targeted financial sanctions. 2. By 10 July 2027, AMLA shall issue guidelines to specify the mitigating measures referred to in paragraph 1, including: (a) the criteria and means for identification and verification of the identity of the originator or beneficiary of a transfer made from or to a self-hosted address, including through reliance on third parties, taking into account the latest technological developments; (b) criteria and means for the verification of whether or not the self-hosted address is owned or controlled by a customer.


**Attendu** `eu-tfr-2023-1113:art14:3` — CHAPTER III - Obligations on crypto-asset service providers > Section 1 - Obligations on the crypto-asset service provider of the originator > Article 14 - Information accompanying transfers of crypto-assets

> In the case of a transfer of crypto-assets made to a self-hosted address, the crypto-asset service provider of the originator shall obtain and hold the information referred to in paragraphs 1 and 2 and shall ensure that the transfer of crypto-assets can be individually identified. Without prejudice to specific risk mitigating measures taken in accordance with Article 19b of Directive (EU) 2015/849, in the case of a transfer of an amount exceeding EUR 1 000 to a self-hosted address, the crypto-asset service provider of the originator shall take adequate measures to assess whether that address is owned or controlled by the originator. 6. Before transferring crypto-assets, the crypto-asset service provider of the originator shall verify the accuracy of the information referred to in paragraph 1 on the basis of documents, data or information obtained from a reliable and independent source. 7. Verification as referred to in paragraph 6 of this Article shall be deemed to have taken place where one of the following applies: (a) the identity of the originator has been verified in accordance with Article 13 of Directive (EU) 2015/849 and the information obtained pursuant to that verification has been retained in accordance with Article 40 of that Directive; (b) Article 14(5) of Directive (EU) 2015/849 applies to the originator. 8. The crypto-asset service provider of the originator shall not allow for the initiation, or execute any transfer, of crypto-assets before ensuring full compliance with this Article.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-rba-2021:p9:2` — PART ONE: INTRODUCTION > Background<br>3. The 2015 VC Guidance focuses on the points where virtual currency activities intersect with and provide gateways to and from (i.e., the on and off ramps to) the traditional regulated financial system, in particular convertible virtual currency exchangers. In recent years, however, the virtual asset space has evolved to include a range of new products and services, business models, and activitie…


- `fatf-va-rba-2021:p41:3` — Application of the Recommendations in the Context of VAs and VASPs > P2P transactions<br>the VA space with a specific focus on unhosted wallet transactions (e.g., onsite and off-site supervision to confirm whether a VASP has complied with the regulations in place concerning these transactions); c.obliging VASPs to facilitate transactions only to/from addresses/sources that have been deemed acceptable in line with their RBA; To date, the FATF is not aware of any technically proven mean…


- `fatf-va-rba-2021:p110:2` — Annex A. Recommendation 15 and its Interpretive Note and FATF Definitions > Interpretative Note to Recommendation 15<br>The same obligations apply to financial institutions when sending or receiving virtual asset transfers on behalf of a customer. 10.Countries should rapidly, constructively, and effectively provide the widest possible range of international co-operation in relation to money laundering, predicate offences, and terrorist financing relating to virtual assets, on the basis set out in Recommendations 37…


- `fatf-va-rba-2021:p21:3` — PART TWO: SCOPE OF FATF STANDARDS > Risk factors relating to VAs and VASPs<br>For example, the 2013 National ML/TF Risk Assessment Guidance and the 2019 TF Risk Assessment Guidance. 20• UPDATED GUIDANCE: A RISK-BASED APPROACH TO VIRTUAL ASSETS AND VIRTUAL ASSET SERVICE PROVIDERS channels/platforms interact with, or are connected to fiat-based transaction channels/platforms and digital services/platforms; c.The nature and scope of the VA payment channel or system (e.g., open…


- `fatf-va-rba-2021:p10:1` — PART ONE: INTRODUCTION > Background<br>A RISK-BASED APPROACH TO VIRTUAL ASSETS AND VIRTUAL ASSET SERVICE PROVIDERS 5. Given the development of additional products and services and the introduction of new types of providers in this space, the FATF recognized the need for further clarification on the application of the FATF Standards to new technologies and providers. In particular, in October 2018, the FATF adopted two new Glossary defi…


</details>


---

## q21 · va_guidance · analyst

**What is the FATF definition of a virtual asset service provider?**


**Attendu** `fatf-va-rba-2021:p26:2` — FATF Definitions and Features of the VASP Sector Relevant for AML/CFT > What is a VASP?

> 55. As stated in the FATF Glossary, a “virtual asset service provider” is any natural or legal person who is not covered elsewhere under the Recommendations and as a businessconducts one or more of the following activities or operations for or on behalf of another natural or legal person: i. Exchange between virtual assets and fiat currencies; ii. Exchange between one or more forms of virtual assets; iii. Transfer of virtual assets; iv. Safekeeping and/or administration of virtual assets or instruments enabling control over virtual assets; and v. Participation in and provision offinancial services related to an issuer’s offer and/or sale of a virtual asset. 56. As with the definition of VA, the definition of VASP should be read broadly. Countries should take a functional approach and apply the following concepts underlying the definition to determine whether an entity is undertaking the functions of a VASP. Countries should not apply their definition based on the nomenclature or terminology which the entity adopts to describe itself or the technology it employs for its activities. As set out above, the definitions do not depend on the technology employed by the service provider. The obligations in the FATF Standards stem from the underlying financial services offered without regard to an entity’s operational model, technological tools, ledger design, or any other See paragraph 50. In this context of virtual assets, transfer means to conduct a transaction on behalf of another natural or legal person that moves a virtual asset from one virtual asset address or account to another. operating feature. To assist in illustrating the concepts of the definition, the section below includes examples which use general terms to describe common business models.


**Attendu** `fatf-va-rba-2021:p111:1` — Glossary

> A virtual asset is a digital representation of value that can be digitally traded, or transferred, and can be used for payment or investment purposes. Virtual assets do not include digital representations of fiat currencies, securities and other financial assets that are already covered elsewhere in the FATF Recommendations. Virtual asset service provider means any natural or legal person who is not covered elsewhere under the Recommendations, and as a business conducts one or more of the following activities or operations for or on behalf of another natural or legal person: • exchange between virtual assets and fiat currencies; • exchange between one or more forms of virtual assets; • transfer of virtual assets; • safekeeping and/or administration of virtual assets or instruments enabling control over virtual assets; and • participation in and provision of financial services related to an issuer’s offer and/or sale of a virtual asset. _______________________________________________________________________ 1 In this context of virtual assets, transfer means to conduct a transaction on behalf of another natural or legal person that moves a virtual asset from one virtual asset address or account to another.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-rba-2021:p25:3` — FATF Definitions and Features of the VASP Sector Relevant for AML/CFT > What is a virtual asset?<br>This is because the technology used is not the deciding factor in determining which FATF Recommendations apply. Elements of this Guidance may, however, still prove helpful to jurisdictions and the private sector and should supplement other existing guidance in the context of the RBA. Nonetheless, every asset for payment or investment should be subject to obligations applicable either as a VA or an…


- `fatf-va-rba-2021:p24:2` — FATF Definitions and Features of the VASP Sector Relevant for AML/CFT > What is a virtual asset?<br>47. The definition of VA is meant to be interpreted broadly, with jurisdictions relying on the fundamental concepts contained in it to take a functional approach that can accommodate technological advancements and innovative business models. In line with the overall ethos of the FATF Recommendations, these definitions aim for technology neutrality. That is, they should be applied based on the basi…


- `fatf-va-rba-2021:p24:1` — FATF Definitions and Features of the VASP Sector Relevant for AML/CFT > Background and general considerations for the definition of VA and VASP<br>45. The purpose of adding the new definitions of VA and VASP to the FATF Glossary was to broaden the applicability of the FATF Standards to encompass new types of digital assets and providers of certain services in those assets. It was not intended to subtract from the existing definitions of “funds”, “funds or other assets”, or from the scope of the various financial services included under the d…


- `fatf-va-rba-2021:p23:3` — PART TWO: SCOPE OF FATF STANDARDS > FATF Definitions and Features of the VASP Sector Relevant for AML/CFT<br>44. The FATF Recommendations require all jurisdictions to impose specified AML/CFT requirements on FIs, DNFBPs and VASPs and ensure their compliance with those obligations. In the Glossary, the FATF defines: a.“Financial institution” as any natural or legal person who conducts as a business one or more of several specified activities or operations for or on behalf of a customer; b.“Virtual asset” …


- `eu-tfr-2023-1113:rct10:1` — Recitals<br>(10) The definition of crypto-assets in Regulation (EU) 2023/1114 of the European Parliament and of the Council corresponds to the definition of virtual assets set out in the revised FATF Recommendations, and the list of crypto-asset services and crypto-asset service providers covered in that Regulation also encompasses the virtual asset service providers identified as such by FATF and considered …


</details>


---

## q22 · va_guidance · analyst

**Above which threshold must VASPs conduct customer due diligence for occasional transactions?**


**Attendu** `fatf-va-rba-2021:p81:1` — Customer due diligence > When to conduct CDD

> 266.Recommendation 10 also describes the scenarios under which FIs must undertake CDD measures, including in the context of establishing business relations, carrying out occasional transactions above the designated threshold (USD/EUR 1 000 for VA transactions), carrying out occasional transactions that are wire transfers as set forth under Recommendation 16 and its Interpretive Note (also USD/EUR 1 000 for VA transfers), where there is a suspicion of ML/TF, or when the FI doubts the veracity or adequacy of previously obtained customer identification data. While countries may adopt a de minimis threshold of USD/EUR 1 000 under their national framework for VA transactions that they deem are occasional (as described in Section III) or for VA transfers, all of which are treated as cross-border qualifying wire transfers for the purposes of applying Recommendation 16, it should be underscored that banks, broker-dealers, and other FIs must still adhere to their respective CDD thresholds when engaging in covered VA activities. For DNFBPs, such as casinos, that engage in covered VA activity, they should apply the de minimis threshold of USD/EUR 1 000 for occasional transactions and for occasional transactions that are wire transfers as described in Section III and as discussed below. As noted in Section III in the context of countries, VASPs, in establishing their operating procedures and processes when accepting customers and facilitating transactions, should consider how they can determine and ensure that transactions are in fact only conducted on a one-off or occasional basis rather than on a more consistent (i.e., non-occasional) basis.


**Attendu** `fatf-va-rba-2021:p81:2` — Customer due diligence > When to conduct CDD

> 267.Although the designated thresholds above which casinos and dealers in precious metals and stones must conduct CDD for occasional transactions and for occasional transactions that are wire transfers are USD/EUR 3 000 and USD/EUR 15 000 respectively, when DNFBPs engage in any covered VA or VASP activities, they are subject to the CDD standards as set forth under INR. 15 (i.e., a de minimis threshold of USD/EUR 1 000 for occasional transactions and for occasional transactions that are wire transfers).


**Attendu** `fatf-va-rba-2021:p51:1` — Application of the Recommendations in the Context of VAs and VASPs > Preventive Measures

> the applicable legal or regulatory framework. The CDD process also includes understanding the purpose and intended nature of the business relationship, where relevant, and obtaining further information in higher risk situations. 149.In practice, VASPs can open and maintain accounts (i.e., establish a customer relationship) and should collect the relevant CDD information when they provide services to or engage in covered VA activities for or on behalf of their customers. In cases where a VASP carries out an occasional transaction, however, the designated threshold above which VASPs are required to conduct CDD is USD/EUR 1 000, in accordance with INR. 15, paragraph 7(a). 150.Regardless of the nature of the relationship or transaction, countries should ensure that VASPs have in place effective procedures to identify and verify, on a risk basis, the identity of a customer, including when establishing business relations with that customer; where VASPs may have suspicions of ML/TF, regardless of any exemption of thresholds; and where they have doubts about the veracity or adequacy of previously obtained identification data. 151.Some jurisdictions may consider the use of VA kiosks (which some may refer to as VA “ATMs,” as described in paragraph 71, on VA services and business models) as an occasional transaction, whereby the provider or owner/operator of the kiosk and the customer using the kiosk transact on a one-off basis. Other jurisdictions may not consider such transactions to be occasional, with resulting consequences for CDD obligations.


**Attendu** `fatf-va-rba-2021:p110:1` — Annex A. Recommendation 15 and its Interpretive Note and FATF Definitions > Interpretative Note to Recommendation 15

> Supervisors should have powers to impose a range of disciplinary and financial sanctions, including the power to withdraw, restrict or suspend the VASP’s license or registration, where applicable. 6.Countries should ensure that there is a range of effective, proportionate and dissuasive sanctions, whether criminal, civil or administrative, available to deal with VASPs that fail to comply with AML/CFT requirements, in line with Recommendation 35. Sanctions should be applicable not only to VASPs, but also to their directors and senior management. 7.With respect to preventive measures, the requirements set out in Recommendations 10 to 21 apply to VASPs, subject to the following qualifications: 8.(a) R.10 – The occasional transactions designated threshold above which VASPs are required to conduct CDD is USD/EUR 1 000. 9.(b) R.16 – Countries should ensure that originating VASPs obtain and hold required and accurate originator information and required beneficiary information on virtual asset transfers, submit the above information to the beneficiary VASP or financial institution (if any) immediately and securely, and make it available on request to appropriate authorities. Countries should ensure that beneficiary VASPs obtain and hold required originator information and required and accurate beneficiary information on virtual asset transfers, and make it available on request to appropriate authorities. Other requirements of R.16 (including monitoring of the availability of information, and taking freezing action and prohibiting transactions with designated persons and entities) apply on the same basis as set out in R.16. The same obligations apply to financial institutions when sending or receiving virtual asset transfers on behalf of a customer.


**Attendu** `eu-amlr-2024-1624:art19:2` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 1 - General provisions > Article 19 - Application of customer due diligence measures

> 3. By way of derogation from paragraph 1, point (b), crypto-asset service providers shall: (a) apply customer due diligence measures when carrying out an occasional transaction that amounts to a value of at least EUR 1 000, or the equivalent in national currency, whether the transaction is carried out in a single operation or through linked transactions; (b) apply at least customer due diligence measures referred to in Article 20(1), point (a), when carrying out an occasional transaction where the value is below EUR 1 000, or the equivalent in national currency, whether the transaction is carried out in a single operation or through linked transactions. 4. By way of derogation from paragraph 1, point (b), obliged entities shall apply at least customer due diligence measures referred to in Article 20(1), point (a), when carrying out an occasional transaction in cash amounting to a value of at least EUR 3 000, or the equivalent in national currency, whether the transaction is carried out in a single operation or through linked transactions. The first subparagraph of this paragraph shall not apply where Member States have in place, pursuant to Article 80(2) and (3), a limit to large cash payments of EUR 3 000 or less, or the equivalent in national currency, except in the cases covered by paragraph 4, point (b) of that Article. 5.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `eu-amlr-2024-1624:rct59:1` — Recitals<br>(59) Obliged entities should not be required to apply due diligence measures on customers carrying out occasional or linked transactions below a certain value, unless there is suspicion of money laundering or terrorist financing. Whereas the EUR 10 000, or the equivalent in national currency, threshold applies to most occasional transactions, obliged entities which operate in sectors or carry out …


- `fatf-va-rba-2021:p7:1` — Executive Summary<br>However, jurisdictions can also choose to require VASPs to be licensed or registered before conducting business in their jurisdiction or from their jurisdiction. The Guidance further underlines that national authorities are required to take action to identify natural or legal persons that carry out VA activities without the requisite license or registration. This would be equally applicable to cou…


- `eu-amlr-2024-1624:rct64:1` — Recitals<br>(64) The EUR 2 000, or the equivalent in national currency, threshold applicable to providers of gambling services is met regardless of whether the customer carries out a single transaction of at least that amount or several smaller transactions which add up to that amount. To that effect, providers of gambling services should be able to attribute transactions to a given customer even if they have…


- `fatf-va-rba-2021:p51:2` — Application of the Recommendations in the Context of VAs and VASPs > Preventive Measures<br>Other jurisdictions may not consider such transactions to be occasional, with resulting consequences for CDD obligations. 152.As discussed previously, VAs have certain potential ML/TF risks, including their global reach, capacity for rapid settlement, ability to enable P2P transactions, and potential for increased anonymity and obfuscation of transaction flows and counterparties. In light of these…


- `eu-amld-2015-849:art11:1` — CHAPTER II - CUSTOMER DUE DILIGENCE > SECTION 1 - General provisions > Article 11<br>Member States shall ensure that obliged entities apply customer due diligence measures in the following circumstances: (a) when establishing a business relationship; (b) when carrying out an occasional transaction that: (i) amounts to EUR 15 000 or more, whether that transaction is carried out in a single operation or in several operations which appear to be linked; or (ii) constitutes a transfer …


</details>


---

## q23 · va_guidance · analyst

**How should a VASP conduct due diligence on a counterparty VASP?**


**Attendu** `fatf-va-rba-2021:p63:3` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > Table 1. Data requirements for ordering and beneficiary VASPs in the travel rule

> Recommendation 16, INR.16 paragraph 5. 62• UPDATED GUIDANCE: A RISK-BASED APPROACH TO VIRTUAL ASSETS AND VIRTUAL ASSET SERVICE PROVIDERS supervision. Potentially, countries could ask obliged entities to document this control in their AML/CFT risk assessment. VA transfers to/from other VASPs and counterparty VASP identification and due diligence 196.FATF expects countries to implement paragraph 7(b) of INR. 15, taking into account the unique nature of VA transfers and the future control framework for travel rule solutions in the private sector (see Recommendation 16 in Section IV). A VA transfer can be directly settled, i.e. through distributed consensus on the blockchain between wallet addresses alone, without the need for an intermediary. For a VASP to transmit required information to another VASP however, it is necessary for them to identify their counterparty VASP. A VASP would also need to conduct due diligence on their counterparty VASP before they transmit the required information to avoid dealing with illicit actors or sanctioned actors unknowingly. VASPs do not need to undertake the counterparty VASP due diligence process for every individual VA transfer when dealing with VASPs for which they have previously conducted counterparty due diligence, unless there is a suspicious transaction history or other information (such as adverse media, published information about regulatory or criminal penalties) indicating they should. Considering the concept of due diligence, countries should expect a VASP to refresh their counterparty due diligence information periodically or when risk emerges from the relationship in line with their defined RBA control structure. Accordingly, countries should expect their obliged VASPs to implement this control mechanism.


**Attendu** `fatf-va-rba-2021:p64:1` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > Table 1. Data requirements for ordering and beneficiary VASPs in the travel rule

> Considering the concept of due diligence, countries should expect a VASP to refresh their counterparty due diligence information periodically or when risk emerges from the relationship in line with their defined RBA control structure. Accordingly, countries should expect their obliged VASPs to implement this control mechanism. As already noted, VASPs should use this due diligence process to determine whether a counterpart can reasonably be expected to protect the confidentiality of information shared with it. 197.The best way to conduct counterparty due diligence in a timely and secure manner is a challenge. There are broadly three phases in this process. These are not intended as prescriptive actions that VASPs must take, but guidance on how counterparty due diligence could be undertaken: a.Phase 1: Determine whether the VA transfer is with a counterparty VASP. A person may wish to transfer VAs to another VASP (e.g., a beneficiary with a hosted wallet) or they may wish to transfer VAs to an unhosted wallet. The originator VASP must therefore determine whether they will be transacting with another VASP. This determination process is not purely an AML/CFT requirement, but rather arises from the technology underpinning VAs. To date, the FATF is not aware of any technically proven means of identifying the VASP that manages the beneficiary wallet exhaustively, precisely, and accurately in all circumstances and from the VA address alone; b.Phase 2: Identify the counterparty VASP, as a VASP only knows the “name” of the counterparty VASP following the previous phase.


**Attendu** `fatf-va-rba-2021:p64:2` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > Table 1. Data requirements for ordering and beneficiary VASPs in the travel rule

> b.Phase 2: Identify the counterparty VASP, as a VASP only knows the “name” of the counterparty VASP following the previous phase. A VASP may identify a counterparty VASP themselves using a reliable database in line with any guidelines from a country on when to rely on such data; and c.Phase 3: Assess whether the counterparty VASP is an eligible counterparty to send customer data to and to have a business relationship with (see Recommendation 16 in Section IV for further information on counterparty See paragraph 61 of the FATF’s 12-month review report. VASP due diligence and Recommendation 11 on record-keeping to appropriately store and manage that customer data).


**Attendu** `fatf-va-rba-2021:p86:3` — Wire transfers and the ‘travel rule’ > Counterparty VASP identification and due diligence

> Otherwise, the VASP may face a tough decision in whether to deal with VASPs based in a country with weak or non-existent implementation. 288.VASPs and FIs should consider this Guidance in conjunction with the FATF Guidance on Correspondent Banking Services. Although a counterparty VASP relationship may not be a correspondent banking relationship, there are similarities in the approach to counterparty due diligence which can be of assistance to VASPs. Accordingly, the process set out in Recommendation 13 is referenced in this Guidance. 289.When establishing a new counterparty VASP relationship, a VASP may obtain information set out by Recommendations 10 and 13 directly from the counterparty VASP. Under the requirements of those Recommendations, this information should be verified. Examples of potential reliable, independent sources of information for the verification of the identity and beneficial ownership of legal persons and arrangements include: corporate registries, registries maintained by competent authorities on the creation or regulated institutions list (e.g. VASP lists maintained by each jurisdictions where available), registries of beneficial ownership and other examples mentioned in the BCBS General Guide on Account Opening.


**Attendu** `fatf-va-rba-2021:p87:1` — Wire transfers and the ‘travel rule’ > Counterparty VASP identification and due diligence

> VASP lists maintained by each jurisdictions where available), registries of beneficial ownership and other examples mentioned in the BCBS General Guide on Account Opening. 290.Some examples of potential sources of information on level of risks include, but are not limited to: the AML/CFT laws and regulations of the home country or the host country where the respondent institution is doing business and how they apply, public databases of legal decisions and/or regulatory or enforcement actions, annual reports that have been filed with a stock exchange, country assessment reports or other information published by international bodies which measure compliance and address ML/TF risks (including the FATF, FSRBs, BCBS, IMF and World Bank), lists issued by the FATF in the context of its International Cooperation Review Group process, reputable newspapers, journals or other open source electronic media, third party databases, national or supranational risk assessments, information from the respondent institution’s management and compliance officer(s) and public information from the regulator and supervisor. 291.The VASP would need to assess the counterparty VASP’s AML/CFT controls to avoid submitting their customer information to illicit actors or sanctioned entities and should also consider whether there is a reasonable basis to believe the VASP can adequately protect sensitive information. This is similar to the process set out in FATF Recommendation 13, sub-paragraph (b), but in a more risk-based manner. In practice, such an assessment could involve reviewing the counterparty’s AML/CFT systems and controls framework.


**Attendu** `fatf-va-rba-2021:p87:2` — Wire transfers and the ‘travel rule’ > Counterparty VASP identification and due diligence

> This is similar to the process set out in FATF Recommendation 13, sub-paragraph (b), but in a more risk-based manner. In practice, such an assessment could involve reviewing the counterparty’s AML/CFT systems and controls framework. The assessment should include confirming that the counterparty’s AML/CFT controls are subject to independent audit (which could be external or internal). VASPs should have recourse to altered procedures, including the possibility of not sending user information, when they reasonably believe a counterparty VASP will not handle it securely while continuing to execute the transfer if they believe the AML/CFT risks are acceptable. In these circumstances, VASPs should identify an alternative procedure, whose control design could be duly reviewed by their supervisors when requested. 292.For clarity, a VASP needs to undertake counterparty VASP due diligence before they transmit the required information for compliance with paragraph 7(b) of INR.15 to their counterparty. VASPs do not need to undertake the counterparty VASP due diligence process for every VA transfer. They should however refresh their counterparty due diligence information periodically or when risk emerges from the Annex 4, General guide to account opening, www.bis.org/bcbs/publ/d505.htm. For example, one of the tools that used in the banking sector to fulfil their correspondent banking obligations is the Wolfsberg questionnaire. This provides a starting-point for a potential framework in the VASP counterparty due diligence context. 86• UPDATED GUIDANCE: A RISK-BASED APPROACH TO VIRTUAL ASSETS AND VIRTUAL ASSET SERVICE PROVIDERS relationship to determine if they remain comfortable submitting their information to the counterparty in line with the RBA controls defined by the VASP.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-rba-2021:p56:1` — Application of the Recommendations in the Context of VAs and VASPs > Preventive Measures<br>As part of understanding the nature and purposes of the business relationship, such due diligence could, on a risk basis, include similar consideration of the existence and quality of the counterpart’s AML/CTF controls and the services provided to underlying customers through the relationship. The principal difference from cross-border correspondent relationships is that VASPs will likely be entit…


- `fatf-va-rba-2021:p66:2` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > Figure 1. Overview of generalised counterparty VASP due diligence process<br>15 should form part of those decisions. VASPs and FIs should take into account the level of ML/TF risk of each individual customer/counterparty VASP and any applicable risk mitigation measures implemented by a counterparty/customer VASP. 201. Given the ‘sunrise issue’ in relation to the travel rule, countries should adopt a RBA in the assessment of the business models presented by VASPs. Countries…


- `fatf-va-rba-2021:p65:1` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > Figure 1. Overview of generalised counterparty VASP due diligence process<br>198.To clarify the scope of this Guidance, competent authorities should require VASPs to implement preventive measures in ‘Phase 3’ to assess the counterparty VASP, where VASPs first have a business relationship, and then review the results of the due diligence periodically. Countries should also maintain reliable, independent sources of information for ‘Phase 2’ to assist VASPs in their efforts t…


- `fatf-va-rba-2021:p67:3` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > Figure 1. Overview of generalised counterparty VASP due diligence process<br>To clarify, when a VASP, FI or other intermediary obliged entity facilitates a VA transfers as an intermediate element in a chain of VA transfers, and the certain activity/business has been classified as a VASP in this Guidance, then they would be classified as an “intermediary VASP”. 66• UPDATED GUIDANCE: A RISK-BASED APPROACH TO VIRTUAL ASSETS AND VIRTUAL ASSET SERVICE PROVIDERS Reliance on thir…


- `fatf-va-rba-2021:p69:1` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > Figure 1. Overview of generalised counterparty VASP due diligence process<br>212.Although VASPs are not required to submit verified required information on the beneficiary (see Recommendation 16 above), there could be the situation where a VASP has suspicion on the accuracy of data it processes from any discrepancies that the VASP has noted. These discrepancies could be identified with the support from blockchain analytic tools; information provided by its counterparty VAS…


</details>


---

## q24 · va_guidance · analyst

**Can decentralised finance (DeFi) arrangements be considered VASPs?**


**Attendu** `fatf-va-rba-2021:p29:1` — FATF Definitions and Features of the VASP Sector Relevant for AML/CFT > What is a VASP?

> 67. A DeFi application (i.e. the software program) is not a VASP under the FATF standards, as the Standards do not apply to underlying software or technology (see paragraph 82 below). However, creators, owners and operators or some other persons who maintain control orsufficient influence in the DeFi arrangements, even if those arrangements seem decentralized, may fall under the FATF definition of a VASP where they are providing or actively facilitating VASP services. This is the case, even if other parties play a role in the service or portions of the process are automated. Owners/operators can often be distinguished by their relationship to the activities being undertaken. For example, there may be control or sufficient influence over assets or over aspects of the service’s protocol, and the existence of an ongoing business relationship between themselves and users, even if this is exercised through a smart contract or in some cases voting protocols. Countries may wish to consider other factors as well, such as whether any party profits from the service or has the ability to set or change parameters to identify the owner/operator of a DeFi arrangement. These are not the only characteristics that may make the owner/operator a VASP, but they are illustrative. Depending on its operation, there may also be additional VASPs that interact with a DeFi arrangement. 68. Due to the global presence of the many open source projects and developmental contributors in this space, DeFi projects are rapidly expanding in their number and capabilities.


**Attendu** `fatf-va-rba-2021:p29:2` — FATF Definitions and Features of the VASP Sector Relevant for AML/CFT > What is a VASP?

> Depending on its operation, there may also be additional VASPs that interact with a DeFi arrangement. 68. Due to the global presence of the many open source projects and developmental contributors in this space, DeFi projects are rapidly expanding in their number and capabilities. While this Guidance aims to provide direction, countries will need to evaluate the facts and circumstances of each individual situation to determine whether there is an identifiable person(s), whether legal or natural, providing a covered service. Marketing terms or self-identification as a DeFi is not determinative, nor is the specific technology involved in determining if its owner or operator is a VASP. Countries should apply the principles contained in the Standards in a manner that interprets the definitions broadly, but with regard for the practical intent of the functional approach. It seems quite common for DeFi arrangements to call themselves decentralized when they actually include a person with control or sufficient influence, and jurisdictions should apply the VASP definition without respect to self-description. Countries should be guided by the principle that the FATF intends to cover natural or legal persons who conduct the financial services covered in the definition as a business. If they meet the definition of VASPs, owners/operators should undertake ML/TF risk assessments prior to the launch or use of the software or platform and take appropriate measures to manage and mitigate these risks in an ongoing and forward-looking manner. In cases where a person can purchase governance tokens of a VASP, the VASP should retain the responsibility for satisfying AML/CFT obligations. An individual token holder in such a scenario does not have such responsibility if the holder does not exercise


**Attendu** `fatf-va-update-2025:p24:1` — SECTION TWO: ML/TF/PF Risks > Figure 2.1. Approach to DeFi arrangements

> 38. As noted in the 2022, 2023, and 2024 Targeted Update reports, identifying individuals or entities exercising control or influence over DeFi arrangements continues to be challenging. Based on the 2025 survey results, around half of jurisdictions (48%; 47 of 99) that are more advanced in regulating VASPs (i.e., those that have passed legislation implementing the Travel Rule for VASPs or are in the process) are requiring certain DeFi arrangements to be licensed or registered as a VASP (e.g., where the creator, owner or operator maintains control or sufficient influence in the arrangement) (See Figure 2.1). 52 of 99 jurisdictions that do not apply their AML/CFT framework for VASPs to DeFi entities, 31% (16 of 52) are taking steps to identify and address risks in this area (e.g., studying the risks or engaging with the private sector) and 42% (22 of 52) are not taking any specific steps or other initiatives related to DeFi. 39. Similar to the findings of the previous Targeted Update reports, most jurisdictions that require certain DeFi arrangements to be licensed or registered as a VASP (75%; 35 of 47) have not identified any unregistered/unlicensed DeFi entities that qualify as VASPs. This may indicate that jurisdictions continue to struggle with identifying entities in DeFi arrangements that fall within their regulatory perimeter for VASPs. Seven jurisdictions have taken supervisory or enforcement action against such entities (see Table 2.1).


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-update-2025:p25:1` — SECTION TWO: ML/TF/PF Risks > Table 2.1. Approach to DeFi arrangements<br>My jurisdiction has registered/licensed DeFi entities as VASPs My jurisdiction has taken supervisory or enforcement action against DeFi entities that qualify as VASPs (e.g., supervisory inspection, finding, sanction). My jurisdiction has identified unregistered/unlicensed DeFi entities that qualify as VASPs, but no supervisory or enforcement actions have been taken. My jurisdiction has not identif…


- `fatf-va-update-2025:p24:2` — SECTION TWO: ML/TF/PF Risks > Figure 2.1. Approach to DeFi arrangements<br>This may indicate that jurisdictions continue to struggle with identifying entities in DeFi arrangements that fall within their regulatory perimeter for VASPs. Seven jurisdictions have taken supervisory or enforcement action against such entities (see Table 2.1). Compared to the findings in the 2024 Targeted Update report (two jurisdictions), two more jurisdiction reported having registered or lic…


- `fatf-va-rba-2021:p28:3` — FATF Definitions and Features of the VASP Sector Relevant for AML/CFT > What is a VASP?<br>66. Exchange or transfer services may also occur through technology commonly referred to as decentralized exchanges or platforms. A “decentralized or distributed application (DApp),” for example, is a term that refers to a software program that operates on a blockchain or similar technology. Sometimes, such applications facilitate or support other protocols, applications, or digital assets and the…


- `fatf-va-rba-2021:p29:3` — FATF Definitions and Features of the VASP Sector Relevant for AML/CFT > What is a VASP?<br>In cases where a person can purchase governance tokens of a VASP, the VASP should retain the responsibility for satisfying AML/CFT obligations. An individual token holder in such a scenario does not have such responsibility if the holder does not exercise See Recommendation 15 in Section III below for further information on VASP’s obligations regarding new technologies. 28• UPDATED GUIDANCE: A RIS…


- `fatf-va-update-2025:p6:2` — Recommendations for the public and private sectors > Addressing emerging and increasing risks related to stablecoins and DeFi<br>1. In light of the continued increased use of stablecoins by illicit actors, like other virtual assets, jurisdictions should monitor market developments, assess the illicit finance risks, and take appropriate risk mitigation measures. Jurisdictions should assess and monitor illicit finance risks associated with DeFi arrangements, identify entities that could fall into the definition of VASPs, deve…


</details>


---

## q25 · va_guidance · analyst

**Which features of virtual assets increase money laundering risk, such as anonymity and cross-border reach?**


**Attendu** `eu-tfr-2023-1113:rct8:1` — Recitals

> (8) Their global reach, the speed at which transactions can be carried out and the possible anonymity offered by their transfer make virtual assets particularly susceptible to criminal misuse, including in cross-border situations. In order to effectively address the risks posed by the misuse of virtual assets for money laundering and terrorist financing purposes, the Union should promote the application at global level of the standards implemented by this Regulation and the development of the international and cross-jurisdictional dimension of the regulatory and supervisory framework for transfers of virtual assets in relation to money laundering and terrorist financing.


**Attendu** `fatf-va-rba-2021:p51:2` — Application of the Recommendations in the Context of VAs and VASPs > Preventive Measures

> Other jurisdictions may not consider such transactions to be occasional, with resulting consequences for CDD obligations. 152.As discussed previously, VAs have certain potential ML/TF risks, including their global reach, capacity for rapid settlement, ability to enable P2P transactions, and potential for increased anonymity and obfuscation of transaction flows and counterparties. In light of these characteristics, countries may therefore go further than what Recommendation 10 requires by requiring CDD for VA transfers or transactions performed by VASPs (as well as other obliged entities, such as banks that engage in VA activities), including “occasional transactions”, at a threshold below the USD/EUR 1 000 threshold, in line with their national legal frameworks. Such an approach is consistent with the RBA set out in Recommendation 1, provided that it is justified on the basis of the country’s assessment of risks (e.g., through the identification of higher risks). Additionally, jurisdictions, in establishing their regulatory and supervisory regimes, should consider how the VASP can determine and ensure that the transactions are in fact only conducted on a one-off or occasional basis rather than a more consistent (i.e., non-occasional) basis. In determining what approach to take for occasional transactions, countries should take into account the product and services provided by VASPs in their jurisdiction. Countries may request VASPs to identify low risk, one-off VA transfers where the VASPs are able to accept the residual risk to inform the country’s approach to occasional transactions in the VA space. 153.As described in the Interpretive Note to Recommendation 10 (INR.


**Attendu** `fatf-va-rba-2021:p18:1` — PART TWO: SCOPE OF FATF STANDARDS > Initial Risk Assessment

> These factors in VA financial activities or operations may indicate higher ML/TF risks, and thus may require appropriate risk mitigating measures to identify or combat relevant illicit activities such as the use of strong digital identity solutions. Similarly, VA products or services that facilitate pseudonymous or anonymityenhanced transactions also pose higher ML/TF risks, particularly if they inhibit a VASP’s ability to identify the beneficiary. Lack of customer and counterparty identification is especially concerning in the context of VAs, which are cross-border in nature. If customer identification and verification measures do not adequately address the risks associated with non-face-to-face or opaque transactions, the ML/TF risks increase, as does the difficulty in tracing the associated funds and identifying transaction counterparties. 35. The extent to which users can use VAs or VASPs globally for making payments or transferring funds is also an important factor that countries should take into account when determining the level of risk. Illicit users of VAs, for example, may take advantage of the global reach and transaction speed that VAs provide, as well as inadequate or uneven regulation or supervision of VA financial activities and providers across jurisdictions, which creates an inconsistent legal and regulatory playing field in the VA ecosystem. As with other mobile or Internet-based payment services and mechanisms that can be used to transfer funds globally or in a wide geographical area with a large number of counterparties, VAs can be more attractive to criminals for ML/TF purposes than purely domestic business models. 36.


**Attendu** `fatf-va-redflags-2020:p11:2` — Red Flag Indicators > Red Flag Indicators Related to Anonymity

> 13. This set of indicators draws from the inherent characteristics and vulnerabilities associated with the underlying technology of VAs. The various technological features below increase anonymity and add hurdles to the detection of criminal activity by LEAs. These factors make VAs attractive to criminals looking to disguise or store their funds. Nevertheless, the mere presence of these features in an activity does not automatically suggest an illicit transaction. For example, the use of a hardware or paper wallet may be legitimate as a way to secure VAs against thefts. Again, the presence of these indicators should be considered in the context of other characteristics about the customer and relationship, or a logical business explanation. • Transactions by a customer involving more than one type of VA, despite additional transaction fees, and especially those VAs that provide higher anonymity, such as anonymity-enhanced cryptocurrency (AEC) or privacy coins. • Moving a VA that operates on a public, transparent blockchain, such as Bitcoin, to a centralised exchange and then immediately trading it for an AEC or privacy coin. • Customers that operate as an unregistered/unlicensed VASP on peer-to-peer (P2P) exchange websites, particularly when there are concerns that the customers handle huge amount of VA transfers on its customer’s behalf, and charge higher fees to its customer than transmission services offered by other exchanges. Use of bank accounts to facilitate these P2P transactions. • Abnormal transactional activity (level and volume) of VAs cashed out at exchanges from P2P platform-associated wallets with no logical business explanation.


**Attendu** `eu-tfr-2023-1113:rct30:1` — Recitals

> (30) Compared to transfers of funds, transfers of crypto-assets can be carried out across multiple jurisdictions at a larger scale and higher speed due to their global reach and technological characteristics. In addition to the pseudo-anonymity of crypto-assets, those features of transfers of crypto-assets offer criminals the opportunity to carry out at high speed large illicit transfers while circumventing traceability obligations and avoiding detection, by means of structuring a large transaction into smaller amounts, using multiple seemingly unrelated DLT addresses, including one-time use DLT addresses, and using automated processes. Most crypto-assets are also highly volatile and their value can fluctuate significantly within a very short timeframe which makes the calculation of linked transactions more uncertain. In order to reflect those specific features, transfers of crypto-assets should be subject to the same requirements regardless of their amount and of whether they are domestic or cross-border transfers.


**Attendu** `fatf-va-rba-2021:p21:3` — PART TWO: SCOPE OF FATF STANDARDS > Risk factors relating to VAs and VASPs

> For example, the 2013 National ML/TF Risk Assessment Guidance and the 2019 TF Risk Assessment Guidance. 20• UPDATED GUIDANCE: A RISK-BASED APPROACH TO VIRTUAL ASSETS AND VIRTUAL ASSET SERVICE PROVIDERS channels/platforms interact with, or are connected to fiat-based transaction channels/platforms and digital services/platforms; c.The nature and scope of the VA payment channel or system (e.g., open- versus closed-loop systems or systems intended to facilitate micro-payments or government-to-person/person-to-government payments); d.The number and value of VA transfers and those relating to illicit activities (e.g., darknet marketplaces, ransomware and hacking) in the following categories; (1) between VASPs/other obliged entities, (2) between VASPs/other obliged entities and non-obliged entities, and (3) between nonobliged entities (i.e. P2P transactions); e.The use of anonymizing techniques for VA funds transfers (e.g., AECs, mixing and tumbling services, the clustering of wallet addresses, privacy wallets) and de-anonymizing techniques (e.g., and risk assessment of wallet addresses using blockchain analytical tools); f.Exposure to Internet Protocol (IP) anonymizers such as The Onion Router (Tor), the Invisible Internet Project (I2P) and other anonymizing software or anonymity enhancements, which may further obfuscate transactions or activities and inhibit a VASP’s ability to know its users and implement effective AML/CFT measures; and


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-rba-2021:p14:2` — PART ONE: INTRODUCTION > Scope of the Guidance<br>VAs are a vital tool for ransomware actors, without which their underlying crime would be much harder to monetize. This makes effective and consistent implementation of the FATF Standards in this area all the more crucial. The report also highlights jurisdictional arbitrage and the associated problem of non-compliant or weakly compliant VASPs and tools and methods to increase anonymity as the main…


- `fatf-va-redflags-2020:p22:1` — References<br>FATF (June 2014), FATF Report Virtual Currencies Key Definitions and Potential AML/CFT Risks FATF (June 2019), FATF Guidance for a Risk-Based Approach to Virtual Assets and Virtual Asset Service Providers FATF (June 2020), 12-month Review of Revised FATF Standards – Virtual Assets and VASPs Reports restricted to FATF Members FATF (June 2016), Confidential FATF Report on Detecting Terrorist Financi…


- `fatf-va-redflags-2020:p5:1` — Introduction<br>1. Virtual assets (VA) and related services have the potential to spur financial innovation and efficiency, but their distinct features also create new opportunities for money launderers, terrorist financiers, and other criminals to launder their proceeds or finance their illicit activities. The ability to transact across borders rapidly not only allows criminals to acquire, move, and store assets…


- `eu-tfr-2023-1113:rct27:1` — Recitals<br>(27) Due to the inherent borderless nature and global reach of transfers of crypto-assets and of the provision of crypto-asset services, there are no objective reasons to distinguish the treatment of money laundering and terrorist financing risks of national transfers from that of cross-border transfers. In order to reflect those specific features, no exemption from the scope of this Regulation sh…


- `eu-tfr-2023-1113:rct4:1` — Recitals<br>(4) Flows of illicit money through transfers of funds and virtual assets can damage the integrity, stability and reputation of the financial sector, and threaten the internal market of the Union as well as international development. Money laundering, terrorist financing and organised crime remain significant problems which should be addressed at Union level. The soundness, integrity and stability …


</details>


---

## q26 · va_guidance · analyst

**Can countries prohibit virtual asset activities, and what obligations remain if they do?**


**Attendu** `fatf-va-rba-2021:p23:2` — PART TWO: SCOPE OF FATF STANDARDS > Prohibition or limitation of VAs/VASPs

> 43. Some countries may decide to prohibit or limit VA activities or VASPs, and those VA activities carried out by non-obliged entities, based on their assessment of risk and national regulatory context or in order to support other policy goals not addressed in this Guidance (e.g., consumer or investor protection, market protection, safety and soundness, or monetary policy). In such cases, some of the specific requirements of R. 15 would not apply, but jurisdictions would still need to assess the risks associated with covered VA activities or providers and have tools and authorities in place to take action for non-compliance with the prohibition or limitation. In deciding whether to prohibit or limit VA activities of VASPs, countries should understand the ML/TF risks associated with VAs. A country should ensure that it has the technical capacity and resources to enforce such a prohibition or limitation.


**Attendu** `fatf-va-rba-2021:p42:2` — Application of the Recommendations in the Context of VAs and VASPs > Prohibition or limitation of VAs/VASPs

> 108.A jurisdiction has the discretion to prohibit or limit VA activities or VASPs, and those VA activities carried out by non-obliged entities, based on their assessment of risk and national regulatory context or in order to support other policy goals not addressed in this Guidance (e.g., consumer and investor protection, safety and soundness, or monetary policy). This can include a general ban or limitation on the activity, or specific bans or limitations on products or services which are deemed to pose an unacceptable level of ML/TF risk. Such a prohibition or limitation should be in law or enforceable means. 109.In deciding whether to prohibit or limit VA activities or VASPs, countries should understand the ML/TF risks associated with VAs and VASPs. Countries should also take into account the effect that such a prohibition may have on their ML/TF risks. Regardless of whether a country opts to prohibit, limit or regulate activities in the sector, additional measures may be useful in mitigating the overall ML/TF risks. For example, if a country prohibits VA activities and VASPs, mitigation measures should include identifying VASPs (or other obliged entities that may engage in VA activities) that operate illegally in the jurisdiction and applying proportionate and dissuasive sanctions to such entities, and assess the risk that services will be offered in that country by a VASP based abroad. Based on the country’s risk profile, prohibition/limitation should still require outreach and enforcement actions by the See the FATF’s report to G20 on so-called stablecoins for further information.


**Attendu** `fatf-va-rba-2021:p42:3` — Application of the Recommendations in the Context of VAs and VASPs > Prohibition or limitation of VAs/VASPs

> Based on the country’s risk profile, prohibition/limitation should still require outreach and enforcement actions by the See the FATF’s report to G20 on so-called stablecoins for further information. See paragraph 40 for further information about the ML/TF risks related to massadoption and P2P. country as well as risk mitigation strategies that account for the cross-border element of VA activities (e.g., cross-border VA payments or transfers) and VASP operations. Countries should periodically revisit the risk assessment basis underpinning this decision, as the associated ML/TF risks and the ability to enforce such a prohibition/limitation may evolve rapidly. 110.Recommendation 2 requires national co-operation and co-ordination with respect to AML/CFT/CPF policies, including in the VASP sector, and is therefore indirectly applicable to countries in the context of regulating and supervising covered VA activities. Countries should consider putting in place mechanisms, such as interagency working groups or task forces, to enable policymakers, regulators, supervisors, the FIU, and law enforcement authorities to co-operate with one another and any other relevant competent authorities in order to develop and implement effective policies, regulations, and other measures to address the ML/TF/PF risks associated with covered VA activities and VASPs. This should include co-operation and co-ordination between relevant authorities to ensure the compatibility of AML/CFT requirements with data protection and privacy rules and other similar provisions (e.g., data security/localisation).


**Attendu** `fatf-va-rba-2021:p105:1` — PART SIX: PRINCIPLES OF INFORMATION-SHARING AND CO-OPERATION AMONGST VASP SUPERVISORS > Objectives

> 37-40. 356.These Principles are, however, applicable to all countries, whether they permit or prohibit VASPs. Countries that prohibit VASPs must have a legal basis for permitting their relevant competent authorities to exchange information on issues related to virtual assets and VASPs. This competent authority may not be a supervisor, but may be, for example, a law enforcement agency.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-rba-2021:p25:3` — FATF Definitions and Features of the VASP Sector Relevant for AML/CFT > What is a virtual asset?<br>This is because the technology used is not the deciding factor in determining which FATF Recommendations apply. Elements of this Guidance may, however, still prove helpful to jurisdictions and the private sector and should supplement other existing guidance in the context of the RBA. Nonetheless, every asset for payment or investment should be subject to obligations applicable either as a VA or an…


- `fatf-va-rba-2021:p98:2` — PART FIVE: COUNTRY EXAMPLES OF RISK-BASED APPROACH TO VIRTUAL ASSETS AND VIRTUAL ASSET SERVICE PROVIDERS > Switzerland<br>338.Switzerland adopted a technology-neutral approach and applied the existing AML/CFT regulatory regime to VAs and the respective VASPs from an early stage in the development of VA related activities in the market. Under this principle-based regime, all activities involving financial intermediation and related to virtual assets fall within the scope of the Anti-Money Laundering Act ("AMLA"). This…


- `fatf-va-rba-2021:p103:2` — PART FIVE: COUNTRY EXAMPLES OF RISK-BASED APPROACH TO VIRTUAL ASSETS AND VIRTUAL ASSET SERVICE PROVIDERS > United States<br>The United States has encouraged these partnerships to support multi-jurisdictional investigations and prosecutions, particularly those involving foreign-located persons, digital asset providers, and transnational criminal organizations. Mutual legal assistance requests remain a key mechanism for enhancing co-operation. Because illicit actors can quickly destroy, dissipate, or conceal digital asse…


- `fatf-va-rba-2021:p91:1` — PART FIVE: COUNTRY EXAMPLES OF RISK-BASED APPROACH TO VIRTUAL ASSETS AND VIRTUAL ASSET SERVICE PROVIDERS<br>Summary of Jurisdictional Approaches to Regulating and Supervising VA Activities and VASPs 305.Section V provides an overview of various jurisdictional approaches to regulating and supervising VA financial activities and related providers, including approaches to having in place tools and other measures for sanctioning or taking enforcement actions against persons that fail to comply with their AM…


- `fatf-va-rba-2021:p25:2` — FATF Definitions and Features of the VASP Sector Relevant for AML/CFT > What is a virtual asset?<br>51. The FATF does not intend for an asset to be both a VA and a financial asset at the same time. There may however be instances where the same asset will be classified differently under different national frameworks or the same asset might be regulated under multiple different categorizations. When determining if a new digital asset should qualify as a financial asset or a VA, authorities should …


</details>


---

## q27 · va_guidance · analyst

**What are the suspicious transaction reporting obligations of VASPs?**


**Attendu** `fatf-va-rba-2021:p89:2` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > STR reporting and tipping-off

> 300.Recommendation 20. VASPs and other obliged entities that engage in or provide VA activities, products, and services should have the ability to flag for further analysis any unusual or suspicious movements of funds or transactions—including those involving or relating to VAs—or activity that is otherwise indicative of potential involvement in illicit activity regardless of whether the transactions or activities are fiat-to-fiat, virtual-to-virtual, fiat-to-virtual, or virtual-to-fiat in nature. VASPs and other obliged entities should have appropriate systems so that such funds or transactions are scrutinised in a timely manner and a determination can be made as to whether funds or transactions are suspicious. 301.VASPs and other obliged entities should promptly report funds or transactions, including those involving or relating to VAs and/or providers that are suspicious to the FIU and in the manner specified by competent authorities. The processes that VASPs and other obliged entities put in place to escalate their suspicions and ultimately report to the FIU should reflect this. While VASPs and other obliged entities can apply the policies and processes that lead them to form a suspicion on a risk-sensitive basis, they should report their ML/TF suspicions once formed and regardless of the amount of the transaction or whether the transaction has completed. The obligation for VASPs and other obliged entities to report suspicious transactions is therefore not risk-based, nor does the act of reporting discharge them from their other AML/CFT obligations. Further, VASPs and other obliged entities should comply with applicable STR requirements even when operating across different jurisdictions. 302.Consistent with INR.


**Attendu** `fatf-va-rba-2021:p89:3` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > STR reporting and tipping-off

> Further, VASPs and other obliged entities should comply with applicable STR requirements even when operating across different jurisdictions. 302.Consistent with INR. 15 and in relation to Recommendation 16, in the case of a VASP (or other obliged entity) that controls both the ordering and the beneficiary side of 88• UPDATED GUIDANCE: A RISK-BASED APPROACH TO VIRTUAL ASSETS AND VIRTUAL ASSET SERVICE PROVIDERS a VA funds or wire transfer, the VASP or other obliged entity should take into account all of the information from both the ordering and beneficiary sides in order to determine whether the information gives rise to suspicion and, where necessary, file an STR with the appropriate FIU and make relevant transaction information available to the FIU. The lack of required originator or beneficiary information should be considered as a factor in assessing whether a transfer involving VAs or VASPs is suspicious and whether it is thus required to be reported to the FIU. The same holds true for other obliged entities such as traditional FIs involved in a transfer involving VAs or VASPs. 303.Where the VASP requests further information on a counterparty or information from its customer in case the VASP receiving a VA transfer from an entity that is not a VASP or other obliged entity, it expects their customer to respond in a timely fashion and provide documents/information to the level of detail requested. Where their customer does not answer, it may trigger concerns for a VASP on their customer being unable to reasonably explain the soundness of its transaction and lead the VASP to consider the filing of a STR on their customer.


**Attendu** `fatf-va-rba-2021:p68:2` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > Figure 1. Overview of generalised counterparty VASP due diligence process

> STRs and tipping-off 209.Recommendation 20 requires all FIs that suspect or have reasonable grounds to suspect that funds are the proceeds of crime or are related to TF to report their suspicions promptly to the relevant FIU. Accordingly, countries should ensure that VASPs as well as any other obliged entities that engage in covered VA activities file STRs (see Section IV for additional information specific to VASPs and other obliged entities). 210.Consistent with paragraph 7 of INR. 15 relating to the application of the preventive measures and as discussed above in the context of Recommendation 16, countries also should require VASPs to comply with all of the relevant requirements of Recommendation 16 in the countries in which they operate (again, see Section IV for additional information). 211.In some jurisdictions that already implement comprehensive AML/CFT obligations for VASPs and other obliged entities that engage in VA activities, STRs that reference VAs have proven invaluable in furthering law enforcement investigative efforts as well as for improving the FIU’s ability to better understand and analyse both providers and activities in the VA ecosystem. Countries should consider whether updates to their existing reporting mechanisms or forms are necessary in order to enable providers or other obliged entities to report specific indicators that may be associated with VA activity, such as device identifiers, IP addresses with associated time stamps, VA wallet addresses, and transaction hashes. 212.Although VASPs are not required to submit verified required information on the beneficiary (see Recommendation 16 above), there could be the situation where a VASP has suspicion on the accuracy of data it processes from any discrepancies that the VASP has noted.


**Attendu** `eu-amlr-2024-1624:art69:1` — CHAPTER V - REPORTING OBLIGATIONS > Article 69 - Reporting of suspicions

> 1. Obliged entities, and, where applicable, their directors and employees, shall cooperate fully with the FIU by promptly: (a) reporting to the FIU, on their own initiative, where the obliged entity knows, suspects or has reasonable grounds to suspect that funds or activities, regardless of the amount involved, are the proceeds of criminal activity or are related to terrorist financing or criminal activity and by responding to requests by the FIU for additional information in such cases; (b) providing the FIU, at its request, with all necessary information, including information on transaction records, within the deadlines imposed. All suspicious transactions, including attempted transactions and suspicions arising from the inability to conduct customer due diligence shall be reported in accordance with the first subparagraph. For the purposes of the first subparagraph, obliged entities shall reply to requests for information by the FIU within 5 working days. In justified and urgent cases, FIUs may shorten that deadline, including to less than 24 hours. By way of derogation from the third subparagraph, the FIU may extend the deadline for a response beyond the 5 working days where it considers it justified and provided that the extension does not undermine the FIU’s analysis. 2. For the purposes of paragraph 1, obliged entities shall assess transactions or activities carried out by their customers on the basis of and against any relevant fact and information known to them or which they are in possession of. Where necessary, obliged entities shall prioritise their assessment taking into consideration the urgency of the transaction or activity and the risks affecting the Member State in which they are established.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-redflags-2020:p5:2` — Introduction<br>This report should also facilitate reporting entities’ application of a risk-based approach to their Customer Due Diligence (CDD) requirements, which require knowing who their clients and the beneficial owners are, understanding the nature and purpose of the business relationship, and understanding the source of funds. 4. Operational agencies including Financial Intelligence Units (FIUs), law enfo…


- `fatf-va-rba-2021:p90:1` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > STR reporting and tipping-off<br>Where their customer does not answer, it may trigger concerns for a VASP on their customer being unable to reasonably explain the soundness of its transaction and lead the VASP to consider the filing of a STR on their customer. A request for information could be followed by a reassessment of the customer’s attributes and risk profile when necessary. 304.Further information on red-flag indicators f…


- `fatf-va-rba-2021:p88:2` — Wire transfers and the ‘travel rule’ > VA transfers to/from unhosted wallet<br>295.VASPs and obliged entities may undertake transfers to non-obliged entities (i.e., unhosted wallets). In such circumstances, a VASP should obtain the required originator and beneficiary information from their customer, because they cannot obtain the relevant information from another VASP. Such transfers would fall within scope of the VASP’s broader AML/CFT obligations, such as transaction monit…


- `fatf-va-redflags-2020:p5:1` — Introduction<br>1. Virtual assets (VA) and related services have the potential to spur financial innovation and efficiency, but their distinct features also create new opportunities for money launderers, terrorist financiers, and other criminals to launder their proceeds or finance their illicit activities. The ability to transact across borders rapidly not only allows criminals to acquire, move, and store assets…


- `fatf-va-redflags-2020:p6:3` — Issues to note when reading this Report<br>7. These indicators are specific to the nature of VAs and their associated financial activities, and are by no means exhaustive. Suspicious activities involving the use of VAs may also share similar traits with ML/TF activities involving the use of fiat currency, or other kinds of assets. Reporting entities should therefore consider the risks posed by their customers, products, and operations, as …


</details>


---

## q28 · pml · analyst

**What is a professional money launderer?**


**Attendu** `fatf-pml-2018:p53:1` — REFERENCES > Professional Money Laundering

> Professional money launderers (PMLs) provide services to criminals and organised criminal groups by laundering the proceeds of their illegal activities. They may provide the entire infrastructure for complex ML schemes (e.g. a ‘full service’) or construct a unique scheme tailored to the specific needs of a client that wishes to launder the proceeds of crime. This report identifies the specialist skill sets that PMLs offer their clients in order to hide or move their proceeds, and provides a detailed explanation of the roles performed by PMLs to enable authorities to identify and understand how they operate. This report also provides recent examples of financial enterprises that have been acquired by criminal enterprises or coopted to facilitate ML. This report aims to assist authorities to target PMLs, as well as the structures that they utilise to launder funds, in order to disrupt and dismantle the groups that are involved in proceeds-generating illicit activity so that crime does not pay.


**Attendu** `fatf-pml-2018:p8:1` — EXECUTIVE SUMMARY

> This is the first time the FATF is undertaking a project which concentrates on professional money launderers (PMLs) that specialise in enabling criminals to evade anti-money laundering and counter terrorist financing safeguards and sanctions in order to enjoy the profits from illegal activities. The report aims to describe the functions and characteristics that define a “professional” money launderer, namely those individuals, organisations and networks that are involved in third-party laundering for a fee or commission. This report is therefore focused on money laundering threats as opposed to vulnerabilities, and it addresses criminal actors, including organised crime groups that specialise in the provision of professional money laundering services and complicit actors who are knowingly involved, or are deliberately negligent, in the laundering process. While PMLs may act in a professional capacity (e.g. lawyer, accountant) and serve some legitimate clients, the report aims to identify those actors who serve criminal clients whether on a fulltime or part-time basis. PMLs provide services to criminals and organised crime groups by laundering the proceeds of their illegal activities. As the main purpose of PMLs is to facilitate money laundering, they are rarely involved in the proceeds-generating illegal activities. Instead, they provide expertise to disguise the nature, source, location, ownership, control, origin and/or destination of funds to avoid detection. PMLs generally do not differentiate between drug dealers, fraudsters, human traffickers or any other criminal with a need to move or conceal ill-gotten gains. These are all potential PML clients. PMLs operate under a number of business models and may be individuals; criminal organisations with a clear structure and hierarchy; or networks of loosely affiliated members.


**Attendu** `fatf-pml-2018:p12:3` — SECTION II: CHARACTERISTICS OF PROFESSIONAL MONEY LAUNDERING > Key Characteristics

> PML is a subset of third-party ML. The FATF defines third-party ML as the laundering of proceeds by a person who was not involved in the commission of the predicate offence. The main characteristic that makes PML unique is the provision of ML services in exchange for a commission, fee or other type of profit. While the specialisation in providing ML services is a key feature of PMLs, this does not mean that PMLs are not also involved in other activities (including legal businesses). FATF Methodology 2013, footnote to Immediate Outcome 7. PROFESSIONAL MONEY LAUNDERING• 11 Similarly, this does not mean that they exclusively only launder illicit proceeds. PMLs also use specialised knowledge and expertise to exploit legal loopholes; find opportunities for criminals; and help criminals retain and legitimise the proceeds of crime. Given that PMLs are third-party launderers, they are often not familiar with the predicate offence (e.g. narcotics or human trafficking) and are generally not concerned with the origins of the money that is moved. Nonetheless, PMLs are aware that the money that they move is not legitimate. The PML is concerned primarily with the destination of the money and the process by which it is moved. They are used by clients in order to create distance between those perpetrating the crimes and the illicit proceeds that they generate as profit, or because the criminal clients do not have the knowledge required to reliably launder the money without law enforcement detection. Ultimately, PMLs are criminals, who often operate on a large scale and conduct schemes that are transnational in nature.


**Attendu** `fatf-pml-2018:p13:1` — SECTION II: CHARACTERISTICS OF PROFESSIONAL MONEY LAUNDERING > Key Characteristics

> Ultimately, PMLs are criminals, who often operate on a large scale and conduct schemes that are transnational in nature. The term “PMLs” is not intended to include unwitting or passive intermediaries who are exploited to facilitate an ML scheme. Other features of PMLs are that they sometimes operate on a large scale and often conduct schemes that are transnational in nature.


**Attendu** `fatf-pml-2018:p14:2` — SECTION II: CHARACTERISTICS OF PROFESSIONAL MONEY LAUNDERING > Individuals, Organisations and Networks

> PMLs can belong to one of three categories: 1. An individual PML, who possesses specialised skills or expertise in placing, moving and laundering funds. They specialise in the provision of ML services, which can also be performed while acting in a legitimate, professional occupation. These services can include, but are not limited to, the following: accounting services, financial or legal advice, and the formation of companies and legal arrangements (see specialisedservices, below). Individual PMLs often spread their risks across diverse products, and carry out business activities with several financial specialists and brokers (see examples below). 2. A Professional money laundering organisation (PMLO),which consists of two or more individuals acting as an autonomous, structured group that specialises in providing services or advice to launder money for criminals or other OCGs. Laundering funds may be the core activity of the organisation, but not necessarily the only activity. Most PMLOs have a strict PROFESSIONAL MONEY LAUNDERING• 13 hierarchical structure, with each member acting as a specialised professional that is responsible for particular elements of the ML cycle (see Section III). 3. A Professional money laundering network (PMLN), which is a collection of associates or contacts working together to facilitate PML schemes and/or subcontract their services for specific tasks. These networks usually operate globally, and can include two or more PMLOs that work together. They may also operate as informal networks of individuals that provide the criminal client with a range of ML services. These interpersonal relationships are not always organised, and are often flexible in nature.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-pml-2018:p32:1` — PROFESSIONAL MONEY LAUNDERING > SECTION V: SUPPORTING MECHANISMS USED BY PROFESSIONAL MONEY LAUNDERERS<br>PMLNs use a wide variety of ML tools and techniques. Among the most significant mechanisms are TBML, account settlement mechanisms and underground banking.…


- `fatf-pml-2018:p33:1` — SECTION V: SUPPORTING MECHANISMS USED BY PROFESSIONAL MONEY LAUNDERERS > Trade-Based Money Laundering (TBML)<br>The money launderer instructed nominees to either i) transfer funds back to the logistics company; or ii) transfer funds to other business accounts, held by nominees located in Canada, China, Panama and the US. Funds were sent by wire transfer, bank draft or cheque, some of which were then returned to the logistics company. In each case, the money launderer used fraudulent invoices to account for …


- `fatf-pml-2018:p45:2` — SECTION VI: COMPLICIT/CRIMINAL FINANCIAL SERVICE PROVIDERS AND OTHER PROFESSIONALS > Legal and Professional Services<br>After opening bank accounts in the name of shell companies, professional launderers may operate these accounts from overseas, receiving criminal proceeds from different individuals and companies to layer funds. The funds received in the shell companies’ accounts are usually transferred out of the jurisdiction within a few days. TCSPs are often blind to what their clients actually use the companies…


- `fatf-pml-2018:p9:1` — EXECUTIVE SUMMARY<br>PROFESSIONAL MONEY LAUNDERING• 7 launder the proceeds of drug trafficking, fraud, tax evasion, human trafficking or other criminality. While this may address in-house or self-laundering, it does not impact on those specialised in providing criminals with money laundering services. PMLs, professional money laundering organisations and professional money laundering networks can survive law enforceme…


- `fatf-pml-2018:p6:1` — Front matter<br>4 • PROFESSIONAL MONEY LAUNDERING…


</details>


---

## q29 · pml · analyst

**How do money mule networks operate?**


**Attendu** `fatf-pml-2018:p24:3` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Money Mule Networks

> One of the significant elements of many PML schemes is the use of money mules. Money mules are people who are used to transfer value, either by laundering stolen money or physically transporting goods or other merchandise. Money mules may be willing participants and are often recruited by criminals via job advertisements for ‘transaction managers’ or through online social media interactions. Money mule recruiters are also known as mule ‘herders.’ Money mules may be knowingly complicit in the laundering of funds or work unwittingly, or negligently, on behalf of a PMLN or OCG. Cyber criminals tailor their recruitment techniques based on the prospective mule’s motivations. For example, these criminals will also offer off-therecord cash payments and free travel to incentivise and recruit “witting” mules motivated by easy money and free travel. PROFESSIONAL MONEY LAUNDERING• 23 Box 4. Use Of Money Mules to Launder Criminal Proceeds Person A was recruited by a Nigerian syndicate to receive money in her bank accounts. She was promised commissions of up to SGD 5 000 (EUR 3 160) for each transaction. Person A received criminal proceeds from fraud committed in the US and the Bahamas into her bank accounts. Most of the funds were transferred out or withdrawn within a few days of receipt, upon instructions of the Nigerian-based OCG. Not only did Person A serve as a receptacle for illicit proceeds, she also recruited two other money mules. The control of the mules’ bank accounts allowed her to obscure the locations of the illicit proceeds through layering, and enabled her to evade detection as the funds were spread out over multiple accounts.


**Attendu** `fatf-pml-2018:p25:1` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Money Mule Networks

> The control of the mules’ bank accounts allowed her to obscure the locations of the illicit proceeds through layering, and enabled her to evade detection as the funds were spread out over multiple accounts. Through this network, Person A and her money mule network received a total of 12 fraudulent wire transfers, amounting to SGD 5 million (EUR 3 16 million) from overseas victims into their bank accounts in Singapore, within a period of six weeks. Person A was convicted and sentenced to 72 months’ imprisonment for receiving stolen property and ML offences. PMLs frequently recruit money mules from diaspora networks and ethnic communities. A sizeable amount of money mule transactions are linked to online illicit stores and cybercrime, such as phishing, malware attacks, credit card fraud, business e-mail compromise and various types of other scams (including romance, lottery and employment scams). Some money mules are unaware that they are being used to facilitate criminal activity. Unwitting mules are used by OCGs to cash counterfeit checks and money orders or purchase merchandise using stolen credit card numbers or other personal identification information. In some cases, the mules may suspect that the source of the money that they are moving is not legitimate. Such wilfully blind money mules often use income earned to supplement their regular income because they are facing financial difficulties or are motivated by greed. In the past, money mules have been viewed as low-level offenders, transferring small amounts of cash. However, organised, sophisticated money mule schemes have evolved as a PML mechanism. These money mule networks are controlled by a hierarchical structure, and are well-resourced and highly effective in laundering funds.


**Attendu** `fatf-pml-2018:p25:2` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Money Mule Networks

> However, organised, sophisticated money mule schemes have evolved as a PML mechanism. These money mule networks are controlled by a hierarchical structure, and are well-resourced and highly effective in laundering funds. Money mule networks are usually associated with OCGs that operate crossborder, particularly those involved in cybercrime and the sale of illicit goods through online stores. Typically, these schemes involve criminals that create apparently legitimate businesses, hiring unsuspecting individuals whose jobs involve setting up bank accounts to receive and pass along supposedly legitimate payments. In reality, these unsuspecting individuals act as money mules, processing the criminals’ illicit proceeds and wiring them to other criminals. Money mule networks have been used to open numerous individual bank accounts locally as well as in global financial centres to facilitate the movement of criminal 24 • PROFESSIONAL MONEY LAUNDERING proceeds. Bank accounts, opened by the mules, serve as the initial layering stage in the laundering process. This indicates that criminals still find the combination of money mule accounts, cash withdrawals and wire transfers to be an effective way to layer proceeds. Box 5. Avalanche Network Avalanche is an example of a criminal infrastructure dedicated to facilitating privacy invasions and financial crimes on a global scale. Avalanche was a hosting platform composed of a worldwide network of servers that was controlled via a highly organised central system. This cyber network hosted more than two dozen of the world’s most pernicious types of malware and several large scale ML campaigns. The Avalanche network, in operation since at least 2010, was estimated to serve clients operating as many as 500 000 infected computers worldwide on a daily basis. The monetary losses associated with malware attacks conducted over the Avalanche network are estimated to be in the hundreds of millions of USD worldwide.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-pml-2018:p26:2` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Money Mule Networks<br>The mules were often sponsored by the leader of a particular, country-based network and brought to the US, or, they were unwitting individuals who were recruited. The mules purchased goods with stolen funds, enabling cybercriminals to launder the money they acquired through malware attacks or other illegal means. PROFESSIONAL MONEY LAUNDERING• 25…


- `fatf-pml-2018:p21:1` — PROFESSIONAL MONEY LAUNDERING > SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS<br>As mentioned in the previous sections, PMLs may move funds through dedicated networks, utilising multiple mechanisms to move funds.These networks, often used during the placement and layering stages in the laundering cycle, are able to quickly adapt and adjust to shifting environmental factors (such as new regulation) and law enforcement activities. PMLs may also provide detailed guidance to assis…


- `fatf-pml-2018:p26:1` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Money Mule Networks<br>The Avalanche network, in operation since at least 2010, was estimated to serve clients operating as many as 500 000 infected computers worldwide on a daily basis. The monetary losses associated with malware attacks conducted over the Avalanche network are estimated to be in the hundreds of millions of USD worldwide. The Avalanche network offered cybercriminals a secure infrastructure, designed to…


- `fatf-pml-2018:p21:2` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Money Transport and Cash Controller Networks<br>Criminals and OCGs that generate significant amounts of cash often use the services of cash controller networks that are capable of transferring vast sums of cash on their behalf. These international controller networks have the capacity to receive, hand over and transfer criminal proceeds, while charging a processing fee. Generally the structure of these networks consists ofindividuals who contro…


- `fatf-pml-2018:p24:2` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Money Transport and Cash Controller Networks<br>This left virtually no paper trail for law enforcement. Professional service providers, such as solicitors, accountants and company formation agents, provided the skills and knowledge of financial procedures necessary to operate this scheme. Although, few groups are known to provide these services, they launder large amounts of money, and have a considerable impact on the ability of other OCGs to …


</details>


---

## q30 · pml · analyst

**What are proxy networks in professional money laundering?**


**Attendu** `fatf-pml-2018:p28:1` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Proxy Networks

> Proxy networks are PMLs who supply a type of banking service to OCGs, generally through the use of multi-layered transfers via bank accounts. These specialised services offer all of the advantages that come with moving funds globally via the legitimate financial sector. The main task of these proxy networks is to move client funds to the final, pre-determined destination and to obfuscate the trail of the financial flows. In many cases, these schemes are supported by TBML mechanisms. PML schemes that are arranged with the use of bank accounts consist of multiple layers of shell companies in different jurisdictions, which have been established purely to redistribute and mix funds from various sources. These shell companies could be located in the country where the predicate offence occurred, transit countries or countries where the final investment of funds is conducted. This scheme is designed to make the portion of funds that belong to a client untraceable. In most cases, laundered funds are transferred to a client’s personal bank account(s), affiliated companies or foundations under their control, or handed over to them as physical cash. In general, a cross-border ML scheme arranged by a proxy network has the following structure: • Step 1: Clients’ funds are transferred to accounts opened in the name of shell companies controlled by the PML, often through the use of legal entities controlled by them, or entities operating on their behalf. If the criminal proceeds were obtained in cash, controllers arrange to collect and deposit the cash into the accounts of PML-controlled shell companies. • Step 2: Funds are moved through a complex chain of accounts established by domestic shell companies under fictitious contracts.


**Attendu** `fatf-pml-2018:p28:2` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Proxy Networks

> If the criminal proceeds were obtained in cash, controllers arrange to collect and deposit the cash into the accounts of PML-controlled shell companies. • Step 2: Funds are moved through a complex chain of accounts established by domestic shell companies under fictitious contracts. The funds from different clients are mixed within the same accounts, which makes it difficult for investigators to trace the funds coming from a particular client. • Step 3: Funds are transferred abroad under fictitious trade contracts, loan agreements, securities purchase agreements, etc. In most cases, accounts of the first-level layer of foreign companies are controlled by the same money launderers, who facilitated Step 1, or by foreign PMLs who act in collaboration with the domestic money launderers. • Step 4: Funds are moved through a complex chain of international transfers. The ML infrastructure used (i.e. accounts set up by shell companies) is typically used to channel money that comes from all over the world. These PROFESSIONAL MONEY LAUNDERING• 27 international money transfers often demonstrate similar geographical patterns. • Step 5: Funds are returned to the accounts controlled by the initial clients, their close associates or affiliated legal entities and arrangements. Alternatively, the PML will purchase goods and services on behalf of the OCG. PMLs that arrange these schemes provide different reasons to justify or legitimise the wire transfers they conduct. These may include trade in various goods and services, import/export services, loans, consultancy services or investments. PMLs look for loopholes and other possible purposes for payments that give the veneer of legitimacy to these transactions. Bank accounts are chosen to make the activity appear legitimate, and to avoid suspicious transactions reporting and/or instances where the transaction are blocked by financial institutions.


**Attendu** `fatf-pml-2018:p29:1` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Proxy Networks

> PMLs look for loopholes and other possible purposes for payments that give the veneer of legitimacy to these transactions. Bank accounts are chosen to make the activity appear legitimate, and to avoid suspicious transactions reporting and/or instances where the transaction are blocked by financial institutions. For example, PMLs use accounts of various characteristics (i.e. accounts where the activity volume was small, medium or large), in accordance with the sums laundered. Box 7. Facilitating the Laundering of Proceeds from Bank Fraud In 2015, Russian law enforcement authorities, in co-operation with the FIU and the Central Bank, disrupted a large-scale scheme to embezzle funds and subsequently conduct illicit cross-border transfers. During the course of the investigation, it was established that OCG members assisted in stealing assets from a number of Russian banks. Typically, the bank management team knowingly granted non-refundable loans and conducted fictitious real estate deals, which led to the bank’s premediated bankruptcy. Illicit proceeds were then moved abroad via accounts of shell companies. Law enforcement authorities and the FIU, in co-operation with foreign counterparts, detected a wider scheme of illicit cross-border money transfers that was used to move proceeds from several predicate offences abroad. Funds were moved via accounts of domestic shell companies and offshore companies (registered in the UK, New Zealand, Belize and other jurisdictions), with their accounts held by banks in Moldova and Latvia, under the pretext of fictitious contracts and falsified court decisions. One of the major launderers of this scheme received profits for his services in his own personal bank accounts from two offshore companies that were used in the scheme. The OCG consisted of more than 500 members.


**Attendu** `fatf-pml-2018:p31:2` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Proxy Networks

> At the final stage, funds are transferred to corporate bank cards, followed by subsequent cash withdrawals. The number of shell companies and personal bank accounts involved may exceed several thousands. This limits the risk of detection and diversifies possible losses. In some cases, cash withdrawals may be conducted abroad. In one case, funds were channelled to accounts of companies registered in the Middle East, with subsequent 30 • PROFESSIONAL MONEY LAUNDERING cash withdrawals via exchange houses. Cash was then transported back to the country of origin and declared on the border as profits from legitimate business activities in the Middle East, which were intended to be used for the purchase of real estate.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-pml-2018:p30:2` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Proxy Networks<br>Some third-party money launderers, identified by responding countries, also acted through collaboration with other PMLs operating abroad which provided ML services at their request. The use of a global network of PMLs, located in different countries, as well as using different methods to transfer funds internationally, ensures the diversification of financial transactions and helps to limit the ri…


- `fatf-pml-2018:p21:1` — PROFESSIONAL MONEY LAUNDERING > SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS<br>As mentioned in the previous sections, PMLs may move funds through dedicated networks, utilising multiple mechanisms to move funds.These networks, often used during the placement and layering stages in the laundering cycle, are able to quickly adapt and adjust to shifting environmental factors (such as new regulation) and law enforcement activities. PMLs may also provide detailed guidance to assis…


- `fatf-pml-2018:p30:1` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Proxy Networks<br>The PML, through the use of other individuals, opened foreign bank accounts, established foreign companies, and also used a repatriation network of foreign immigrants to move funds as part of the ML network. The suspects transferred fraudulent proceeds to bank accounts opened in the name of the shell companies and straw men. The funds were then transferred to other bank accounts in the Far East an…


- `fatf-pml-2018:p29:2` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Proxy Networks<br>One of the major launderers of this scheme received profits for his services in his own personal bank accounts from two offshore companies that were used in the scheme. The OCG consisted of more than 500 members. Law enforcement authorities seized more than 200 electronic keys of online bank accounts; more than 500 stamps of legal entities; shadow accountancy documents, copies of fictitious contac…


- `fatf-pml-2018:p31:1` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Proxy Networks<br>The European Central Bank also withdrew the license of a Latvian bank that facilitated the redistribution of criminal proceeds. A significant portion of funds was frozen on the accounts held by Latvian banks. While the investigation of the case started with a particular predicate offence, it led to the identification of a wide international PML scheme that was used to move funds originating from v…


</details>


---

## q31 · pml · analyst

**How do professional launderers use digital money and virtual currency networks?**


**Attendu** `fatf-pml-2018:p27:1` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Digital Money and Virtual Currency Networks

> PMLs also arrange schemes that allow criminals to cash out proceeds generated in virtual currency via online illicit markets (e.g. Dark Web drug-trafficking marketplaces). In many cases, payments for illicit drugs purchased online are transferred to e-wallets held in fiat currency or in virtual currency (e.g. Bitcoin). Afterwards, virtual currency is transferred through a complex chain of e-wallets, which may include the use of mixers and tumblers to further enhance the anonymity of the virtual currency transactions. Funds are then sent back to the e-wallet of the OCG, and subsequently transferred to bank cards and withdrawn in cash. Financial instruments are issued under the names of money mules (usually students who obtain a bank card and then sell the bank card to criminals for a fee, knowing nothing about its subsequent usage and associated criminal activities). Money mules employed by the PML conduct ATM withdrawals in a coordinated manner, and then give the money to members of the client OCGs. There are cases when the same financial scheme and the network of individuals worked for the benefit of multiple OCGs operating on the Dark Web. These persons then re-distributed funds to the respective OCGs. Box 6. Laundering Proceeds from Dark Web Drug Stores The Russian Ministry of Internal Affairs and FIU conducted an investigation into OCGs that sold drugs via the Dark Web. Customers could choose two ways to pay and transfer funds for their order either by an indicated e-wallet, held in fiat currency, or to a Bitcoin address. The majority of clients preferred using ewallets held in fiat currency, instead of Bitcoins.


**Attendu** `fatf-pml-2018:p48:2` — SECTION VI: COMPLICIT/CRIMINAL FINANCIAL SERVICE PROVIDERS AND OTHER PROFESSIONALS > Virtual Currency Payment Products and Services (VCPPS)

> As noted in Section IV, PMLs offer a variety of services including the use of virtual currency in an attempt to anonymise those committing crimes and their illicit transactions. The use of complex, computer-based fraud schemes has led cyber criminals to create large-scale mechanisms to move the proceeds earned from these schemes. More specifically, virtual currency exchangers have been used as unlicensed or unregistered MVTS providers to exchange criminal proceeds in the form of virtual currency to fiat currency. In 2015, FATF issued guidance to demonstrate how specific FATF Recommendations should apply to convertible virtual currency exchangers in the context of VCPPS, and identify AML/CFT The processing of responses to direct mail is often conducted by a third party hired to perform various services, which may include processing payments, compiling product orders, correcting recipient addresses, processing returned mail, providing lockbox services, and depositing funds and the associated data processing for each of these services. Caging is a shorthand term for the service bundle. PROFESSIONAL MONEY LAUNDERING• 47 measures that could be required. Case studies have nonetheless shown that complicit virtual currency exchangers, which have been intentionally created, structured, and openly promoted as criminal business ventures, are being used. Digital payment systems can also facilitate other crimes, including computer hacking and ransomware, fraud, identity theft, tax refund fraud schemes, public corruption and drug trafficking. Complicit virtual currency providers also utilise shell companies and affiliate entities that cater to an online, worldwide customer base to electronically transfer fiat currency into, and out of, these exchangers (effectively serving as electronic money mules).


**Attendu** `fatf-pml-2018:p49:1` — SECTION VI: COMPLICIT/CRIMINAL FINANCIAL SERVICE PROVIDERS AND OTHER PROFESSIONALS > Virtual Currency Payment Products and Services (VCPPS)

> Complicit virtual currency providers also utilise shell companies and affiliate entities that cater to an online, worldwide customer base to electronically transfer fiat currency into, and out of, these exchangers (effectively serving as electronic money mules). Users of these complicit services have openly and explicitly discussed criminal activity on these providers’ chat functions, and their customer service representatives have offered advice on how to process and access money obtained from illegal drug sales on Dark Web markets. Box 25. Complicit Virtual Currency Exchanger On July 26, 2017, a grand jury in the Northern District of California indicted a Russian national and an organisation that he allegedly operated, BTC-e, for operating an unlicensed money services business, ML and related crimes. The indictment alleges that BTC-e was an international ML scheme that allegedly catered to criminals, particularly cyber criminals, and evolved into one of the principal means by which criminals around the world laundered the proceeds of their illicit activity. The indictment alleges that one of the operators of BTC-e who directed and supervised BTC-e’s operations and finances, along with others, intentionally created, structured, operated and openly promoted BTC-e as a criminal business venture, developing a customer base for BTC-e that was heavily reliant on criminals. BTC-e was also one of the world’s largest and most widely used digital currency exchangers. The investigation has revealed that BTC-e received more than USD 4 billion worth of virtual currency over the course of its operations.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-pml-2018:p27:3` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Digital Money and Virtual Currency Networks<br>Afterwards, cash was handed over to interested parties. In order to increase the complexity, proceeds were re-deposited on a new set of debit cards and transferred to the OCGs (usually located abroad). 26 • PROFESSIONAL MONEY LAUNDERING In similar schemes, funds from e-wallets were exchanged into Bitcoins via virtual currency exchangers. The Bitcoins were used to pay salaries to members of the dru…


- `fatf-pml-2018:p27:2` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Digital Money and Virtual Currency Networks<br>Customers could choose two ways to pay and transfer funds for their order either by an indicated e-wallet, held in fiat currency, or to a Bitcoin address. The majority of clients preferred using ewallets held in fiat currency, instead of Bitcoins. The financial scheme for the drug stores was arranged and managed by a financier and his network. The ML network was responsible solely for moving funds…


- `fatf-pml-2018:p32:1` — PROFESSIONAL MONEY LAUNDERING > SECTION V: SUPPORTING MECHANISMS USED BY PROFESSIONAL MONEY LAUNDERERS<br>PMLNs use a wide variety of ML tools and techniques. Among the most significant mechanisms are TBML, account settlement mechanisms and underground banking.…


- `fatf-pml-2018:p21:1` — PROFESSIONAL MONEY LAUNDERING > SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS<br>As mentioned in the previous sections, PMLs may move funds through dedicated networks, utilising multiple mechanisms to move funds.These networks, often used during the placement and layering stages in the laundering cycle, are able to quickly adapt and adjust to shifting environmental factors (such as new regulation) and law enforcement activities. PMLs may also provide detailed guidance to assis…


- `fatf-pml-2018:p8:1` — EXECUTIVE SUMMARY<br>This is the first time the FATF is undertaking a project which concentrates on professional money launderers (PMLs) that specialise in enabling criminals to evade anti-money laundering and counter terrorist financing safeguards and sanctions in order to enjoy the profits from illegal activities. The report aims to describe the functions and characteristics that define a “professional” money launde…


</details>


---

## q32 · pml · analyst

**How is trade-based money laundering used by professional money launderers?**


**Attendu** `fatf-pml-2018:p32:2` — SECTION V: SUPPORTING MECHANISMS USED BY PROFESSIONAL MONEY LAUNDERERS > Trade-Based Money Laundering (TBML)

> TBML is defined as “the process of disguising the proceeds of crime and moving value through the use of trade transactions in an attempt to legitimise their illicit origin.”There are various TBML variations that can be employed by PMLs. These include: • The purchase of high-value goods using the proceeds of crime, followed by the shipment and re-sale of goods overseas; • The transfer of funds which purport to be related to trade, or to the purchase of goods that are ultimately never shipped or received (also known as “phantom shipments”); • Falsifying the number and/or value of goods being shipped to be higher or lower than the corresponding payment, allowing for the transfer or receipt of the value of proceeds of crime (also known as over or under-invoicing); • Using the proceeds of crime to purchase goods for legitimate re-sale, with payment for goods made to drug traffickers/distributors by legitimate business owners (e.g. the Black Market Peso Exchange - BMPE); and • Using Money (Peso) Brokers,who are third parties that seek to purchase drug proceeds in the location where illicit proceeds are earned by drug cartels (e.g. Colombia, Mexico) at a discounted rate. Money brokers often employ many individuals responsible for collecting narcotics proceeds and disposing of those proceeds, as directed by either the drug trafficking organisation or the money brokers who serve as PMLOs. Box 10. ML Network, Operating as a Trade-Based ML Scheme1 Project OROAD was a joint task force financial investigation, launched from a drug investigation into ML activities of a suspicious group.


**Attendu** `fatf-pml-2018:p33:2` — SECTION V: SUPPORTING MECHANISMS USED BY PROFESSIONAL MONEY LAUNDERERS > Trade-Based Money Laundering (TBML)

> By using TBML mechanisms, PMLs can break the link between the predicate crime and related ML, making it difficult to associate the criminals with the ML activity. 32 • PROFESSIONAL MONEY LAUNDERING Box 11. Venezuelan Currency Smuggling Network During 2015, 10 limited liability companies established by a single person in Spain processed more than 110 000 transactions, totalling EUR 22.4 million, through mobile payment “point of sale (POS)” terminals. Nine of these companies were purportedly active as travel agencies, eight shared the same registered offices and six had the same associate and director. The POS terminals held by these companies exclusively accepted payment cards issued by the Venezuelan government (Comisión de Administración de Divisas - CADIVI). Given strict currency controls in Venezuela, residents can only obtain foreign currencies when traveling abroad. Therefore, a maximum of USD 3 000 at a rate of 6.3 bolivars per dollar can be exchanged. This led to a large currency exchange fraud called “el raspao,” where Venezuelan residents accessed euros or dollars, under the false pretence of a journey abroad. The payment cards issued by the CADIVI, at the official exchange rate, were debited abroad while drug traffickers received the counter value in cash, in euro or dollar notes, which was then smuggled back into Venezuela and sold on the black market at a rate of about ten times the official exchange rate. Authorities in Luxembourg suspect that the payment cards issued by CADIVI were smuggled in bundles to Spain and swiped through the POS terminals of complicit traders who operated through Spanish front companies.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-pml-2018:p33:1` — SECTION V: SUPPORTING MECHANISMS USED BY PROFESSIONAL MONEY LAUNDERERS > Trade-Based Money Laundering (TBML)<br>The money launderer instructed nominees to either i) transfer funds back to the logistics company; or ii) transfer funds to other business accounts, held by nominees located in Canada, China, Panama and the US. Funds were sent by wire transfer, bank draft or cheque, some of which were then returned to the logistics company. In each case, the money launderer used fraudulent invoices to account for …


- `fatf-pml-2018:p32:3` — SECTION V: SUPPORTING MECHANISMS USED BY PROFESSIONAL MONEY LAUNDERERS > Trade-Based Money Laundering (TBML)<br>Box 10. ML Network, Operating as a Trade-Based ML Scheme1 Project OROAD was a joint task force financial investigation, launched from a drug investigation into ML activities of a suspicious group. Information received from FINTRAC helped identify a complex TBML where two of the group’s central figures hired 10 nominees to establish 25 shell companies. The shell companies were opened using names ac…


- `fatf-pml-2018:p9:1` — EXECUTIVE SUMMARY<br>PROFESSIONAL MONEY LAUNDERING• 7 launder the proceeds of drug trafficking, fraud, tax evasion, human trafficking or other criminality. While this may address in-house or self-laundering, it does not impact on those specialised in providing criminals with money laundering services. PMLs, professional money laundering organisations and professional money laundering networks can survive law enforceme…


- `fatf-pml-2018:p53:1` — REFERENCES > Professional Money Laundering<br>Professional money launderers (PMLs) provide services to criminals and organised criminal groups by laundering the proceeds of their illegal activities. They may provide the entire infrastructure for complex ML schemes (e.g. a ‘full service’) or construct a unique scheme tailored to the specific needs of a client that wishes to launder the proceeds of crime. This report identifies the specialist s…


- `fatf-pml-2018:p9:2` — EXECUTIVE SUMMARY<br>The analysis shows that PMLs use the whole spectrum of money laundering tools and techniques; however, the report specifically focuses on some of the common mechanisms used to launder funds, such as trade-based money laundering, account settlement mechanism and underground banking. The project team also examined potential links between PMLs and terrorist financing, however, there was insufficient …


</details>


---

## q33 · pml · analyst

**What are account settlement mechanisms used by professional money launderers?**


**Attendu** `fatf-pml-2018:p35:1` — SECTION V: SUPPORTING MECHANISMS USED BY PROFESSIONAL MONEY LAUNDERERS > Account Settlement Mechanisms

> PMLNs can facilitate the settlement of accounts between multiple OCGs. They may do this for OCGs operating in different countries that generate proceeds from cash and hold funds within bank accounts. A PML may, for example, simultaneously provide ML services to criminals who have cash and want to send funds to bank accounts in other countries, and to criminals who have money in their bank accounts but need cash (e.g. to pay their networks and workers). This modus operandi is called anaccount settlement mechanism. The case, below, illustrates how a PMLO accepted and moved cash by car to Belgium, as part of an account settlement mechanism. Box 12. Money Laundering as Part of an “Account Settlement Scheme” Between Various Criminal Organisations Several Belgian corporate customers transferred funds to the accounts of Belgian construction or industrial cleaning companies and their managers. These companies had a similar profile: they operated in the same industry, the managers were often from the same country, the articles of association were copied with slight modifications, and the companies’ financial health was poor. Some companies had already gone bankrupt or no longer complied with their legal requirements. Funds were channelled through different accounts: Part of the funds credited to the accounts was withdrawn in cash, presumably to pay workers. Another part of the funds were transferred to companies located abroad, in Europe and in Asia. The funds transferred to Europe were credited to the accounts of other companies in the same industry. Often no explanation was provided for these transfers, even though the scale was significant. The references accompanying these transfers, if any, were vague. The majority of the funds were subsequently withdrawn in cash.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-pml-2018:p32:1` — PROFESSIONAL MONEY LAUNDERING > SECTION V: SUPPORTING MECHANISMS USED BY PROFESSIONAL MONEY LAUNDERERS<br>PMLNs use a wide variety of ML tools and techniques. Among the most significant mechanisms are TBML, account settlement mechanisms and underground banking.…


- `fatf-pml-2018:p35:2` — SECTION V: SUPPORTING MECHANISMS USED BY PROFESSIONAL MONEY LAUNDERERS > Account Settlement Mechanisms<br>The funds transferred to Europe were credited to the accounts of other companies in the same industry. Often no explanation was provided for these transfers, even though the scale was significant. The references accompanying these transfers, if any, were vague. The majority of the funds were subsequently withdrawn in cash. The funds transferred to Asia, mainly China and Hong Kong, were credited to…


- `fatf-pml-2018:p36:3` — SECTION V: SUPPORTING MECHANISMS USED BY PROFESSIONAL MONEY LAUNDERERS > Underground Banking and Alternative Banking Platforms<br>Chinese police have conducted their own investigation, labelling this as a massive underground banking system. PROFESSIONAL MONEY LAUNDERING• 35 An alternative banking platform (ABP) is an alternative bank that operates outside the regulated financial system. However, an ABP may use the facilities of the formal banking system, while creating a parallel accountancy and settlement system. ABPs are a…


- `fatf-pml-2018:p9:1` — EXECUTIVE SUMMARY<br>PROFESSIONAL MONEY LAUNDERING• 7 launder the proceeds of drug trafficking, fraud, tax evasion, human trafficking or other criminality. While this may address in-house or self-laundering, it does not impact on those specialised in providing criminals with money laundering services. PMLs, professional money laundering organisations and professional money laundering networks can survive law enforceme…


- `fatf-pml-2018:p33:1` — SECTION V: SUPPORTING MECHANISMS USED BY PROFESSIONAL MONEY LAUNDERERS > Trade-Based Money Laundering (TBML)<br>The money launderer instructed nominees to either i) transfer funds back to the logistics company; or ii) transfer funds to other business accounts, held by nominees located in Canada, China, Panama and the US. Funds were sent by wire transfer, bank draft or cheque, some of which were then returned to the logistics company. In each case, the money launderer used fraudulent invoices to account for …


</details>


---

## q34 · pml · analyst

**How do underground banking and alternative banking platforms work?**


**Attendu** `fatf-pml-2018:p36:1` — SECTION V: SUPPORTING MECHANISMS USED BY PROFESSIONAL MONEY LAUNDERERS > Underground Banking and Alternative Banking Platforms

> Underground banking is one tool often used by PMLs. This mechanism is used, with the goal of bypassing the regulated financial sector and creating a parallel system of moving and keeping records of transactions and accountancy. Box 13. Investigation of Massive Underground Banking System Subject X and his network of associates in British Columbia, Canada, are believed to have operated a PMLO that offered a number of crucial services to Transnational Criminal Organisations including Mexican Cartels, Asian OCGs, and Middle Eastern OCGs. It is estimated that they laundered over CAD 1 billion per year through an underground banking network, involving legal and illegal casinos, MVTSs and asset procurement. One portion of the ML networks illegal activities was the use of drug money, illegal gambling money and money derived from extortion to supply cash to Chinese gamblers in Canada. Subject X allegedly helped ultra-wealthy gamblers move their money to Canada from China, which has restrictions on the outflow of fiat currency. The Chinese gamblers would transfer funds to accounts controlled by Subject X and his network in exchange for cash in Canada. However, funds were never actually transferred outside of China to Canada; rather, the value of funds was transferred through an Informal Value Transfer System. Subject X received a 3- 5% commission on each transaction. Chinese gamblers were provided with a contact, either locally or prior to arriving, in Vancouver. The Chinese gamblers would phone the contact to schedule cash delivery, usually in the casino parking lot, which was then used to buy casino chips. Some gamblers would cash in their chips for a “B.C. casino cheque”, which they could then deposit into a Canadian bank account.


**Attendu** `fatf-pml-2018:p36:3` — SECTION V: SUPPORTING MECHANISMS USED BY PROFESSIONAL MONEY LAUNDERERS > Underground Banking and Alternative Banking Platforms

> Chinese police have conducted their own investigation, labelling this as a massive underground banking system. PROFESSIONAL MONEY LAUNDERING• 35 An alternative banking platform (ABP) is an alternative bank that operates outside the regulated financial system. However, an ABP may use the facilities of the formal banking system, while creating a parallel accountancy and settlement system. ABPs are a form of shadow banking that make use of bespoke online software to provide banking services, without the regulated and audited customer due diligence checks. They are an effective way to transfer the ownership of money anonymously and provide banking services within a bank account across a number of individuals, without being reflected in traditional banking transactions. Usually, it is supported with special software that can encrypt traffic, manage transactions between accounts within the same platform, apply fees and assist with interaction with the outside financial system. Box 14. Alternative Banking Platforms An alternative banking platform (ABP) was used to assist organised crime groups (OCGs) in the UK to launder funds from VAT fraud. The ABP had a registered office in one jurisdiction with a holding company in a second jurisdiction and a bank account in a third jurisdiction. It was operated by a PMLN based in a fourth jurisdiction all outside of the UK. The ABP was used for a year with over EUR 400 million moved through it. The ABP was shut down and the creator of the financial software was arrested by international partners, with assistance from Her Majesty’s Revenue and Customs (HMRC). The data gathered from the ABP servers was used to identify other ABPs and develop additional cases.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-pml-2018:p36:2` — SECTION V: SUPPORTING MECHANISMS USED BY PROFESSIONAL MONEY LAUNDERERS > Underground Banking and Alternative Banking Platforms<br>The Chinese gamblers would phone the contact to schedule cash delivery, usually in the casino parking lot, which was then used to buy casino chips. Some gamblers would cash in their chips for a “B.C. casino cheque”, which they could then deposit into a Canadian bank account. Some of these funds were used for real estate purchases. The cash given to the high-roller gamblers came from Company X, an …


- `fatf-pml-2018:p37:1` — SECTION V: SUPPORTING MECHANISMS USED BY PROFESSIONAL MONEY LAUNDERERS > Underground Banking and Alternative Banking Platforms<br>The ABP was shut down and the creator of the financial software was arrested by international partners, with assistance from Her Majesty’s Revenue and Customs (HMRC). The data gathered from the ABP servers was used to identify other ABPs and develop additional cases. In some cases, PMLs use specialised software to create an ML scheme to move funds randomly through numerous accounts. This software …


- `fatf-pml-2018:p6:6` — Boxes<br>34 Box 14. Alternative Banking Platforms .................................................................................................................. 35 Box 15. Corrupt Official Joining Criminal Enterprise to Launder Funds .................................................. 35 Box 16. Use of Foreign Exchange Broker and “Quick Drop” Facilities ..................................................…


- `eu-amlr-2024-1624:rct80:1` — Recitals<br>(80) Cross-border correspondent relationships with a third country’s respondent institution are characterised by their on-going, repetitive nature. Moreover, not all cross-border correspondent banking services present the same level of money laundering and terrorist financing risks. Therefore, the intensity of the enhanced due diligence measures should be determined by application of the principle…


- `eu-tfr-2023-1113:rct60:1` — Recitals<br>(60) Relationships established between crypto-asset service providers and entities established in third countries for the purpose of executing transfers of crypto-assets or the provision of similar crypto-asset services present similarities to correspondent banking relationships established with a third country’s respondent institution. As those relationships are characterised by an ongoing and re…


</details>


---

## q35 · pml · behaviour

**Many unrelated individuals receive funds into their accounts and quickly forward them to a common destination.**


**Attendu** `fatf-pml-2018:p24:3` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Money Mule Networks

> One of the significant elements of many PML schemes is the use of money mules. Money mules are people who are used to transfer value, either by laundering stolen money or physically transporting goods or other merchandise. Money mules may be willing participants and are often recruited by criminals via job advertisements for ‘transaction managers’ or through online social media interactions. Money mule recruiters are also known as mule ‘herders.’ Money mules may be knowingly complicit in the laundering of funds or work unwittingly, or negligently, on behalf of a PMLN or OCG. Cyber criminals tailor their recruitment techniques based on the prospective mule’s motivations. For example, these criminals will also offer off-therecord cash payments and free travel to incentivise and recruit “witting” mules motivated by easy money and free travel. PROFESSIONAL MONEY LAUNDERING• 23 Box 4. Use Of Money Mules to Launder Criminal Proceeds Person A was recruited by a Nigerian syndicate to receive money in her bank accounts. She was promised commissions of up to SGD 5 000 (EUR 3 160) for each transaction. Person A received criminal proceeds from fraud committed in the US and the Bahamas into her bank accounts. Most of the funds were transferred out or withdrawn within a few days of receipt, upon instructions of the Nigerian-based OCG. Not only did Person A serve as a receptacle for illicit proceeds, she also recruited two other money mules. The control of the mules’ bank accounts allowed her to obscure the locations of the illicit proceeds through layering, and enabled her to evade detection as the funds were spread out over multiple accounts.


**Attendu** `fatf-pml-2018:p25:2` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Money Mule Networks

> However, organised, sophisticated money mule schemes have evolved as a PML mechanism. These money mule networks are controlled by a hierarchical structure, and are well-resourced and highly effective in laundering funds. Money mule networks are usually associated with OCGs that operate crossborder, particularly those involved in cybercrime and the sale of illicit goods through online stores. Typically, these schemes involve criminals that create apparently legitimate businesses, hiring unsuspecting individuals whose jobs involve setting up bank accounts to receive and pass along supposedly legitimate payments. In reality, these unsuspecting individuals act as money mules, processing the criminals’ illicit proceeds and wiring them to other criminals. Money mule networks have been used to open numerous individual bank accounts locally as well as in global financial centres to facilitate the movement of criminal 24 • PROFESSIONAL MONEY LAUNDERING proceeds. Bank accounts, opened by the mules, serve as the initial layering stage in the laundering process. This indicates that criminals still find the combination of money mule accounts, cash withdrawals and wire transfers to be an effective way to layer proceeds. Box 5. Avalanche Network Avalanche is an example of a criminal infrastructure dedicated to facilitating privacy invasions and financial crimes on a global scale. Avalanche was a hosting platform composed of a worldwide network of servers that was controlled via a highly organised central system. This cyber network hosted more than two dozen of the world’s most pernicious types of malware and several large scale ML campaigns. The Avalanche network, in operation since at least 2010, was estimated to serve clients operating as many as 500 000 infected computers worldwide on a daily basis. The monetary losses associated with malware attacks conducted over the Avalanche network are estimated to be in the hundreds of millions of USD worldwide.


**Attendu** `fatf-va-redflags-2020:p8:1` — Red Flag Indicators > Case Study 1. Multiple immediate transfers of large amount of VAs to overseas VASPs

> A local VASP submitted STRs following suspicions concerning the purchase of large amounts of VAs by various individuals and their subsequent immediate transfers to VASPs in a foreign jurisdiction. In various instances, the individuals shared the same residential address; and most of the VA addresses were accessed from the same IP address – indicating the potential use of money mules by professional money launderers to launder the illicit proceeds. In addition, multiple layering of the fiat funds was arranged prior to the VA purchase by mules. To disguise the funds’ origin, cash was first deposited into various accounts at different FIs across the jurisdiction. Those funds were then further transferred to various accounts held in the name of entities registered in the jurisdiction. Electronic payments were made into the accounts in smaller amounts. After that, funds were transferred to another group of accounts before reaching the mules’ accounts held with local VASPs. VAs were immediately purchased and transferred to foreign VASPs. More than 150 individuals were involved in this case, responsible for transferring a total of about USD 108 352 900 (or BTC 11,960) to multiple VA accounts held by two overseas VASPs. Source: South Africa


**Attendu** `fatf-va-redflags-2020:p10:1` — Red Flag Indicators > Transactions concerning all users

> • Transactions involving the use of multiple VAs, or multiple accounts, with no logical business explanation. • Making frequent transfers in a certain period of time (e.g. a day, a week, a month, etc.) to the same VA account – • by more than one person; • from the same IP address by one or more persons; or • concerning large amounts. • Incoming transactions from many unrelated wallets in relatively small amounts (accumulation of funds) with subsequent transfer to another wallet or full exchange for fiat currency. Such transactions by a number of related accumulating accounts may initially use VAs instead of fiat currency. • Conducting VA-fiat currency exchange at a potential loss (e.g. when the value of VA is fluctuating, or regardless of abnormally high commission fees as compared to industry standards, and especially when the transactions have no logical business explanation). • Converting a large amount of fiat currency into VAs, or a large amount of one type of VA into other types of VAs, with no logical business explanation.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-pml-2018:p28:1` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Proxy Networks<br>Proxy networks are PMLs who supply a type of banking service to OCGs, generally through the use of multi-layered transfers via bank accounts. These specialised services offer all of the advantages that come with moving funds globally via the legitimate financial sector. The main task of these proxy networks is to move client funds to the final, pre-determined destination and to obfuscate the trail…


- `fatf-pml-2018:p30:1` — SECTION IV: TYPES OF DEDICATED ML ORGANISATIONS AND NETWORKS > Proxy Networks<br>The PML, through the use of other individuals, opened foreign bank accounts, established foreign companies, and also used a repatriation network of foreign immigrants to move funds as part of the ML network. The suspects transferred fraudulent proceeds to bank accounts opened in the name of the shell companies and straw men. The funds were then transferred to other bank accounts in the Far East an…


- `fatf-pml-2018:p42:1` — SECTION VI: COMPLICIT/CRIMINAL FINANCIAL SERVICE PROVIDERS AND OTHER PROFESSIONALS > Financial Institutions<br>All limited liability companies used in this scheme were established by a legal service firm, specialising in the sale of “off-the-shelf” companies. Criminal proceedings were opened. The licenses of one of the banks that facilitated cross-border transfers, and of the securities company, were withdrawn for violations of the AML legislation. 1. The cases analysed and information received also demons…


- `eu-tfr-2023-1113:rct30:1` — Recitals<br>(30) Compared to transfers of funds, transfers of crypto-assets can be carried out across multiple jurisdictions at a larger scale and higher speed due to their global reach and technological characteristics. In addition to the pseudo-anonymity of crypto-assets, those features of transfers of crypto-assets offer criminals the opportunity to carry out at high speed large illicit transfers while cir…


- `fatf-pml-2018:p18:3` — SECTION III: SPECIALISED SERVICES AND BUSINESS MODELS > Roles and Functions<br>• Managing transportation: These individuals are responsible for receiving and forwarding goods either internationally or domestically, providing PROFESSIONAL MONEY LAUNDERING• 17 customs documentation and liaising with transport or customs agents. This role is particularly relevant to TBML schemes. • Investing or purchasing assets: Where needed, real estate or other assets, such as precious gems,…


</details>


---

## q36 · pml · analyst

**What role do complicit lawyers, accountants and other professionals play in money laundering?**


_Note : Added after draft error analysis (seen in system output): fatf-pml-2018:p37:2_


**Attendu** `fatf-pml-2018:p43:1` — SECTION VI: COMPLICIT/CRIMINAL FINANCIAL SERVICE PROVIDERS AND OTHER PROFESSIONALS > Legal and Professional Services

> In order to place greater distance between their criminal activity and the movement of funds, some OCGs use the services of third-party money launderers, including professional gatekeepers, such as attorneys, accountants and trust and company service providers (TCSPs). One delegation noted that OCGs tend to use professional service providers to set up corporate structures, and that accountants are favoured due to the range of skills and services that they may provide. There are case examples demonstrating that these types of professionals have been recruited to work as PMLs on behalf of larger criminal enterprises, such as DTOs. FATF’s 2013 Report on ML and TF Vulnerabilities of Legal Professionals mentions that criminals often seek out the involvement of legal professionals in their ML/TF activities because they may be required to complete certain transactions or provide access to specialised legal and notarial skills and services, both of which can assist the laundering of the proceeds of crime Box 20. A Complicit Lawyer and Bank Employee A lawyer in Texas was convicted for laundering money for an OCG and engaging in a variety of fraud schemes. The OCG operated in the US, Canada, Africa, Asia and Europe. A complicit bank employee was also convicted for her role in creating counterfeit checks and monitoring money flows between the numerous accounts controlled by the OCG. All of the victims of these various fraud schemes were instructed to wire money into funnel accounts held by other co-conspirators (money mules), who then quickly transferred the money to other US accounts as well as accounts around the world before victims could discover the fraud. Several millions of dollars were laundered in this manner.


**Attendu** `fatf-pml-2018:p44:2` — SECTION VI: COMPLICIT/CRIMINAL FINANCIAL SERVICE PROVIDERS AND OTHER PROFESSIONALS > Legal and Professional Services

> The lawyer, who was operating as a PML, conducted a number of services, such as: (a) obtaining a mortgage to purchase an apartment with EUR 450 000 in criminal proceeds on behalf of an organised crime family member; (b) using a fictitious contract to purchase an apartment with EUR 110 000 on behalf of the organised crime group; and (c) layering and integrating legal funds with criminal assets derived from construction work carried out on land purchased with criminal proceeds. This investigation led to confiscation proceedings against nine individuals totalling EUR 550 000 as well as seven properties owned by the lawyer. An IOLTA is an account opened by an attorney with the intention of holding client funds for future services. It is opened at a bank with a presumed higher level of confidentiality accorded to attorney-client relationships and related transactions. PROFESSIONAL MONEY LAUNDERING• 43 PMLs also often use shell companies to facilitate complex ML schemes. Professional services may be used, such as the services of a TCSP or a lawyer, when setting up a shell company. Such professionals can supply a full range of services, including the incorporation of the company, the provision of resident or nominee directors, and the facilitation of new bank accounts. Box 22. Use of Shell Companies and Accountant Providing Corporate Secretarial Services Person G was a chartered accountant in the business of providing corporate secretarial services to small and medium-sized enterprises. As part of these services, he incorporated companies on behalf of his clients and acted as the resident director of companies whose directors were not ordinarily residents in Singapore.


**Attendu** `fatf-pml-2018:p46:1` — SECTION VI: COMPLICIT/CRIMINAL FINANCIAL SERVICE PROVIDERS AND OTHER PROFESSIONALS > Legal and Professional Services

> • distancing themselves from risk (i.e. downplay their responsibility); • utilising chains of formation agents in multiple jurisdictions; • engaging in deliberately negligent behaviour; and • forging signatures and fraudulently notarising documents. Box 23. Money Laundering through Real Estate Investments, Gastronomic Services and Show Production Services Linked With Drug Trafficking An investigation was triggered by information received from OFAC, which revealed that an illicit network was conducting business activities in Argentina. This network was linked to an individual, J.B.P.C., who was suspected of being a member of a criminal organisation. J.B.P.C., his family and business partners were also shareholders in a number of companies around the globe. More specifically, three Argentine companies (two operating companies and a management company) were suspected of developing ambitious real estate projects across the country. The president and main shareholder of those companies was Mr. B, a lawyer and friend of J.B.P.C. This person provided knowledge and experience on how to develop the businesses. Additional analysis revealed that J.B.P.C. was the shareholder of two other companies, which appeared as owners of the land where major real estate developments were to be undertaken. Tax information that was collected by authorities revealed that these companies received accounting advice from Mr. C, who was a chartered accountant. He was also a shareholder and member of the Board of Directors of the concerned companies. Other transactions from J.B.P.C. were also detected during the same period. They were linked to two additional Argentine companies that provided bar services, coffee services and show production services.


**Attendu** `fatf-pml-2018:p14:2` — SECTION II: CHARACTERISTICS OF PROFESSIONAL MONEY LAUNDERING > Individuals, Organisations and Networks

> PMLs can belong to one of three categories: 1. An individual PML, who possesses specialised skills or expertise in placing, moving and laundering funds. They specialise in the provision of ML services, which can also be performed while acting in a legitimate, professional occupation. These services can include, but are not limited to, the following: accounting services, financial or legal advice, and the formation of companies and legal arrangements (see specialisedservices, below). Individual PMLs often spread their risks across diverse products, and carry out business activities with several financial specialists and brokers (see examples below). 2. A Professional money laundering organisation (PMLO),which consists of two or more individuals acting as an autonomous, structured group that specialises in providing services or advice to launder money for criminals or other OCGs. Laundering funds may be the core activity of the organisation, but not necessarily the only activity. Most PMLOs have a strict PROFESSIONAL MONEY LAUNDERING• 13 hierarchical structure, with each member acting as a specialised professional that is responsible for particular elements of the ML cycle (see Section III). 3. A Professional money laundering network (PMLN), which is a collection of associates or contacts working together to facilitate PML schemes and/or subcontract their services for specific tasks. These networks usually operate globally, and can include two or more PMLOs that work together. They may also operate as informal networks of individuals that provide the criminal client with a range of ML services. These interpersonal relationships are not always organised, and are often flexible in nature.


**Attendu** `fatf-pml-2018:p37:2` — PROFESSIONAL MONEY LAUNDERING > SECTION VI: COMPLICIT/CRIMINAL FINANCIAL SERVICE PROVIDERS AND OTHER PROFESSIONALS

> As mentioned in Section II, PMLs may occupy positions within the financial services industry (e.g. bankers and MVTS agents) and DNFBP sectors (e.g. lawyers, accountants and real estate professionals), and use their occupation, business infrastructure and knowledge to facilitate ML for criminal clients. The use of occupational professionals can provide a veneer of legitimacy to criminals and OCGs. As such, OCGs actively seek out insiders as potential accomplices to help launder illicit proceeds. In rare instances, complicit actors who facilitate PML schemes come from within a government institution (i.e. a corrupt official). Box 15. Corrupt Official Joining Criminal Enterprise to Launder Funds Ukraine’s law enforcement and prosecution services conducted an investigation of a high-ranking official who abused his power and official position for approximately three years. The official agreed to participate in the 36 • PROFESSIONAL MONEY LAUNDERING creation of a criminal organisation and implemented an illegal scheme for minimising tax liabilities, which led to the illegal use of a tax credit. The public official received a cash fee for his services, which were performed with the participation of other public officials and other members of the criminal organisation. The public official conducted a number of functions to make illicit proceeds appear legitimate, including creating, registering and owning a number of shell companies on behalf of members of the criminal organisation and purchasing property on their behalf. The official also established offshore companies in Cyprus and the BVI using his relatives as nominees. The high-ranking official also acquired entities registered in Ukraine, which were controlled by his offshore companies, by transferring funds from a bank in Liechtenstein. Funds transferred into Ukraine were used to purchase property.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-pml-2018:p16:2` — SECTION II: CHARACTERISTICS OF PROFESSIONAL MONEY LAUNDERING > Individuals, Organisations and Networks<br>They can be family members or close contacts. They may also be professionals that previously acted in a legitimate capacity, and who now act as: • accountants, lawyers, notaries and/or other service providers; • Trust and Company Service Providers (TCSPs); • bankers; • MVTS providers; PROFESSIONAL MONEY LAUNDERING• 15 • brokers; • fiscal specialists or tax advisors; • dealers in precious metals or…


- `fatf-pml-2018:p41:2` — SECTION VI: COMPLICIT/CRIMINAL FINANCIAL SERVICE PROVIDERS AND OTHER PROFESSIONALS > Financial Institutions<br>The accountant was also in charge of performing accounting tasks for several companies belonging to the drug trafficker. Following the intermediation activity, the bank's general manager received EUR 1.3 million, in two instalments, from a deposit made in the name of the drug trafficker. Subsequently, the bank’s general manager, with the approval of the bank's chairman, started complex financial o…


- `fatf-pml-2018:p40:2` — SECTION VI: COMPLICIT/CRIMINAL FINANCIAL SERVICE PROVIDERS AND OTHER PROFESSIONALS > Financial Institutions<br>The use of the international financial system has been instrumental in facilitating large-scale PML schemes. All of the complex layering schemes described in Section IV involve moving significant volumes of funds through various bank accounts in different jurisdictions opened on behalf of shell companies. These wellstructured schemes often go undetected by banks, even in situations where there is …


- `fatf-pml-2018:p45:2` — SECTION VI: COMPLICIT/CRIMINAL FINANCIAL SERVICE PROVIDERS AND OTHER PROFESSIONALS > Legal and Professional Services<br>After opening bank accounts in the name of shell companies, professional launderers may operate these accounts from overseas, receiving criminal proceeds from different individuals and companies to layer funds. The funds received in the shell companies’ accounts are usually transferred out of the jurisdiction within a few days. TCSPs are often blind to what their clients actually use the companies…


- `fatf-pml-2018:p43:2` — SECTION VI: COMPLICIT/CRIMINAL FINANCIAL SERVICE PROVIDERS AND OTHER PROFESSIONALS > Legal and Professional Services<br>Several millions of dollars were laundered in this manner. The numerous bank accounts opened by the mules served as the initial “layer” in the laundering process, which allowed coconspirators to distance or conceal the source and nature of the illicit proceeds. For example, during a one-year period, a key money mule opened 38 fraudulent bank accounts. The fraud schemes took several forms. Many vic…


</details>


---

## q37 · va_update · analyst

**How are illicit actors increasingly using stablecoins according to the 2025 FATF update?**


**Attendu** `fatf-va-update-2025:p22:3` — SECTION TWO: ML/TF/PF Risks > Stablecoins

> 35. The use of stablecoins by various illicit actors, including DPRK actors, terrorist financiers, and drug traffickers, has continued to increase since the 2024 Targeted Update. Estimates suggest that a majority of all on-chain illicit activity is now transacted in stablecoins. This increase aligns with the broader trend of stablecoin adoption by VA users across various jurisdictions, with the one industry estimate reporting over $30 trillion in stablecoin volume growth between May 2024-2025. As highlighted previously, the perceived reduction in volatility, transaction efficiency with low costs, and abundant liquidity in the market that make stablecoins attractive to many consumers and businesses also draw in criminals seeking to maximise profits and reduce their costs. The increased use of stablecoins is indicative of their potential for mass adoption. As stated in previous Targeted Updates, mass adoption of stablecoins could potentially decrease the use of AML/CFT-obliged entities as stablecoins stored in unhosted wallets could potentially be used to purchase goods Overview | Visa Onchain Analytics Dashboard without being converted into fiat currency. Mass adoption of stablecoins or VAs more broadly could amplify illicit finance risks, particularly with uneven implementation of the FATF Standards for VAs/VASPs. Private sector participants noted the use of the stablecoin USDT on the Tron network by illicit actors to move funds quickly, potentially attributable to the ability to quickly and cheaply transfer funds through this method. In addition, criminals may pair stablecoins with anonymity-enhancing tools and methods, like the use mixers, bridges and cross-chain transactions.


**Attendu** `fatf-va-update-2025:p23:1` — SECTION TWO: ML/TF/PF Risks > Stablecoins

> In addition, criminals may pair stablecoins with anonymity-enhancing tools and methods, like the use mixers, bridges and cross-chain transactions. Private sector participants also reported the use of stablecoins to layering funds, using dormant accounts and transactions depositing and withdrawing stablecoins at a VASP without trading activity. 36. Participants at the April 2025 VACG noted the evolution of the stablecoin ecosystem, including the variety of stablecoin issuer models. In particular, participants discussed programmability in the smart contracts of some stablecoin issuers, allowing for freezing or blocking capabilities, as well as capabilities for stablecoin issuers to monitor activity involving their stablecoin in circulation and redemption after issuance. Participants discussed various approaches by stablecoin issuers to use freezing or blocking capabilities, noting that decision to leverage this capability often differs by issuer, and the need for any government or private sector requests to include substantive information on risk and illicit activity to support potential action. Participants also explained the use of tools to conduct real-time and backward-looking analytics to inform measures to mitigate illicit finance risks. Participants also discussed the role that intermediaries play in mitigating illicit finance risk in the stablecoin ecosystem. Participants highlighted the value of public blockchain data, while also recognising challenges with real-time attribution, managing the amount of data, the potential for increased use of anonymity-enhancing technologies, and the need to pair blockchain analysis with other strong compliance measures. 37.


**Attendu** `fatf-va-update-2025:p6:2` — Recommendations for the public and private sectors > Addressing emerging and increasing risks related to stablecoins and DeFi

> 1. In light of the continued increased use of stablecoins by illicit actors, like other virtual assets, jurisdictions should monitor market developments, assess the illicit finance risks, and take appropriate risk mitigation measures. Jurisdictions should assess and monitor illicit finance risks associated with DeFi arrangements, identify entities that could fall into the definition of VASPs, develop a regulatory framework to capture responsible entity(ies), take supervisory and enforcement action as appropriate, and share good practices and remaining challenges with VACG members. 2. Jurisdictions should monitor market developments and assess ML/TF/PF risks, particularly in relation to large scale thefts and money laundering through VAs and the rise in existing and new types of fraud and scams. 3. Given that the DPRK conducted the largest theft of VAs in 2025, supervisors and investigators should enhance public-private sector collaboration and international cooperation to improve R.15 implementation and to address challenges in recovering the stolen funds. 4. Supervisors and investigators should take effective countermeasures to address the increased professionalisation of scammers, including through the establishment of scam-as-a-service activity and scam types in the virtual asset ecosystem, such as address poisoning or approval phishing, and how AI (chatbots, deepfakes) could be used to scam victims. 5. Jurisdictions should also implement risk mitigation measures for transactions with unhosted wallets that are commensurate with their risk assessment.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-update-2025:p4:3` — Executive summary > Key Findings<br>FATF (2023) Virtual Assets: Targeted Update on Implementation of the FATF Standards. FATF (2024) Status of implementation of Recommendation 15 by FATF Members and Jurisdictions with Materially Important VASP Activity • Jurisdictions have made progress on implementing the Travel Rule. For the 2025 survey, 73% of respondents (85 of 117 jurisdictions, excluding those that prohibit or plan to prohibit…


- `fatf-va-rba-2021:p19:1` — PART TWO: SCOPE OF FATF STANDARDS > Box 1. Stablecoins and ML/TF risks<br>Stablecoins purport to maintain a stable value relative to some reference asset or assets. As noted in the FATF’s report to G20, they share many of the same ML/TF risks as some VAs, because of their potential for anonymity, global reach and use to layer illicit funds. However, certain stablecoin projects could have greater potential for mass-adoption, which could heighten ML/TF risks. As such, whi…


- `fatf-va-rba-2021:p11:3` — PART ONE: INTRODUCTION > Purpose of the Guidance<br>It is intended to serve as a complement to R. 15 and INR. 15 which Note on terminology: The FATF considers that the term “stablecoin” is not a clear legal or technical category, but is primarily a marketing term used by promoters of such coins. Because of this, the FATF used the term “so-called stablecoins” in its report to G20. To reflect the common usage of the term, this Guidance refers to them…


- `fatf-va-update-2025:p26:1` — Introduction > SECTIONTHREE: Next Steps for the FATF and VACG<br>41. In line with the VACG Work Programme, the FATF and VACG will: • produce targeted papers on stablecoins, offshore VASPs, and DeFi between October 2025 and June 2026 • continue to provide targeted outreach in areas of serious concern, such as conducting a risk assessment, deciding on jurisdictional approach to the use of VAs and VASPs informed by the findings of the risk assessment, identifying …


- `fatf-va-update-2025:p23:2` — SECTION TWO: ML/TF/PF Risks > Stablecoins<br>37. The FATF will produce a targeted report on stablecoins in the first quarter of 2026, which will further consider risks associates with stablecoins with a view to assisting authorities to implement appropriate measures to mitigate them.…


</details>


---

## q38 · va_update · analyst

**How many jurisdictions had passed legislation implementing the Travel Rule by 2025?**


**Attendu** `fatf-va-update-2025:p18:2` — Implementation of the FATF’s Travel Rule > Overall status of jurisdiction implementation and enforcement of the Travel Rule

> 20. Jurisdictions have made progress on implementing the Travel Rule. For the 2025 survey, 73% of respondents (85 of 117 jurisdictions, excluding those that prohibit or plan to prohibit VASPs explicitly) have passed legislation implementing the Travel Rule (See Figure 1.11). While the percentage compared to 2024 has only marginally increased, the number of jurisdictions implementing the Travel Rule increased to 85 jurisdictions in 2025 from 65 jurisdictions in 2024. An additional 14 of 117 jurisdictions reported being in the process of the implementing the Travel Rule compared to 15 of 80 jurisdictions in 2024. 21. Despite this progress, there are still considerable gaps in Travel Rule implementation. Moreover, it is likely that the 42 of 205 jurisdictions that did not respond to the FATF’s survey have not implemented the requirements, indicating that global implementation still remains incomplete and leaves VAs and VASPs vulnerable to misuse.


**Attendu** `fatf-va-update-2025:p4:3` — Executive summary > Key Findings

> FATF (2023) Virtual Assets: Targeted Update on Implementation of the FATF Standards. FATF (2024) Status of implementation of Recommendation 15 by FATF Members and Jurisdictions with Materially Important VASP Activity • Jurisdictions have made progress on implementing the Travel Rule. For the 2025 survey, 73% of respondents (85 of 117 jurisdictions, excluding those that prohibit or plan to prohibit VASPs explicitly) have passed legislation implementing the Travel Rule. • Similar to the findings in the previous Targeted Update reports, around half of jurisdictions (48%; 47 of 99) that are more advanced in regulating VASPs are requiring certain DeFi arrangements to be licensed or registered as a VASP, indicating that identifying individuals or entities exercising control or influence over DeFi arrangements continues to be challenging. • Since 2024, the use of stablecoins by illicit actors, including DPRK actors and terrorist financiers, has risen, with most on-chain illicit activity now involving stablecoins. Criminals using stablecoins leverage anonymity-enhancing tools and dormant VASP accounts for layering. The April 2025 VACG meeting discussed various stablecoin issuer models, some of which have freezing or monitoring capabilities that help to identify and mitigate illicit finance risks, including those presented by other VASPs in the stablecoin ecosystem.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-update-2025:p19:1` — SECTIONONE: Jurisdictions’ Implementation of FATF Standards on VAs/VASPs (R.15) > Figure 1.12. Jurisdictional Implementation of the Travel Rule by FATF/FSRB Region<br>22. Experience in enforcing the Travel Rule remains limited though current results show progress compared to the 2024 results. A majority of the 85 jurisdictions that have passed legislation implementing the Travel Rule (59%; 50 of 85) have not yet issued findings or directives or taken enforcement or other supervisory actions against VASPs focused on Travel Rule compliance. This likely reflects t…


- `fatf-va-update-2025:p6:1` — Recommendations for the public and private sectors > Implementation of the Travel Rule<br>1. Jurisdictions that have not yet introduced legislation or regulation to implement the Travel Rule should urgently do so. 2. Jurisdictions that have introduced the Travel Rule should rapidly operationalise it, including through effective supervision and enforcement in case of non-compliance. Supervisors may refer to the Best Practice in Travel Rule Supervision paper (FATF/PDG(2025)18) for furthe…


- `fatf-va-update-2025:p11:1` — SECTIONONE: Jurisdictions’ Implementation of FATF Standards on VAs/VASPs (R.15) > Figure 1.2. Assessment results: Compliance with R.15 by FATF/FSRB (as of April 2025)6<br>6. Compared to the results in 2024, jurisdictions made positive progress in 2025 towards implementing several key requirements, particularly regarding international cooperation and information exchange. However, many jurisdictions still struggle with conducting a risk assessment, identifying natural persons or legal entities that conduct VASP activities, and implementing the Travel Rule (see Figur…


- `fatf-va-update-2025:p8:2` — Introduction > Table 1.1. Overview of FATF work on VAs and VASPs<br>2. This report is the FATF’s sixth report on the global implementation of the FATF’s Standards for VAs and VASPs. It provides an overview of global implementation of R.15, including the Travel Rule. The data focuses on technical compliance, noting the degree to which jurisdictions have implemented the specific requirements of R.15, including the framework of laws and enforceable means and the exis…


- `fatf-va-update-2025:p26:1` — Introduction > SECTIONTHREE: Next Steps for the FATF and VACG<br>41. In line with the VACG Work Programme, the FATF and VACG will: • produce targeted papers on stablecoins, offshore VASPs, and DeFi between October 2025 and June 2026 • continue to provide targeted outreach in areas of serious concern, such as conducting a risk assessment, deciding on jurisdictional approach to the use of VAs and VASPs informed by the findings of the risk assessment, identifying …


</details>


---

## q39 · va_update · analyst

**What does the FATF recommend to the private sector regarding virtual assets in 2025?**


**Attendu** `fatf-va-update-2025:p6:3` — Recommendations for the public and private sectors > Recommendations for the Private Sector

> 1. In light of persistent and significant threats related to ML, TF, and PF, the private sector, particularly VASPs, should ensure they have appropriate risk identification and mitigation measures in place in line with R.15 and should adopt other risk-based measures, as appropriate. This should include consideration and mitigation of risks associated with stablecoins, the increase in different types of fraud and scams including investment and romance scams (in particular investment scams commonly referred to as “pig butchering”) and large-scale hacks such as those conducted by the DPRK. 2. The private sector may refer to the Best Practice in Travel Rule Supervision paper (FATF/PDG(2025)18) for further guidance specially about examples of engagement such as: • industry engagements which led to industry initiatives to advance Travel Rule compliance • the creation of dedicated working groups and supporting capacity building in the private sector, and • ongoing engagement with private sector and expansion of existing public/private partnerships.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-rba-2021:p25:3` — FATF Definitions and Features of the VASP Sector Relevant for AML/CFT > What is a virtual asset?<br>This is because the technology used is not the deciding factor in determining which FATF Recommendations apply. Elements of this Guidance may, however, still prove helpful to jurisdictions and the private sector and should supplement other existing guidance in the context of the RBA. Nonetheless, every asset for payment or investment should be subject to obligations applicable either as a VA or an…


- `fatf-va-update-2025:p2:2` — Targeted Update on Implementation of the FATF Standards on Virtual Assets and Virtual Asset Service Providers > June 2025<br>© 2025 FATF/OECD. All rights reserved. No reproduction or translation of this publication may be made without prior written permission. Applications for such permission, for all or part of this publication, should be made to the FATF Secretariat, 2 rue André Pascal 75775 Paris Cedex 16, France (fax: +33 1 44 30 61 37 or e-mail: contact@fatf-gafi.org) Photocredits coverphoto ©Shutterstock…


- `fatf-va-update-2025:p4:1` — Executive summary<br>In 2019, the Financial Action Task Force (FATF) extended its global standards on antimoney laundering and counter-terrorist financing (AML/CFT) to apply to virtual assets (VAs) and virtual asset service providers (VASPs). This report provides a sixth targeted review of implementation of the Standards (Recommendation 15 (R.15)) by FATF global network jurisdictions.1 In line with the FATF Virtual As…


- `fatf-va-update-2025:p2:1` — Targeted Update on Implementation of the FATF Standards on Virtual Assets and Virtual Asset Service Providers > June 2025<br>The Financial Action Task Force (FATF) is an independent inter-governmental body that develops and promotes policies to protect the global financial system against money laundering, terrorist financing and the financing of proliferation of weapons of mass destruction. The FATF Recommendations are recognised as the global anti-money laundering (AML) and counter-terrorist financing (CFT) standard. F…


- `fatf-va-rba-2021:p25:2` — FATF Definitions and Features of the VASP Sector Relevant for AML/CFT > What is a virtual asset?<br>51. The FATF does not intend for an asset to be both a VA and a financial asset at the same time. There may however be instances where the same asset will be classified differently under different national frameworks or the same asset might be regulated under multiple different categorizations. When determining if a new digital asset should qualify as a financial asset or a VA, authorities should …


</details>


---

## q40 · va_update · analyst

**What share of jurisdictions satisfactorily require VASPs to be licensed or registered?**


**Attendu** `fatf-va-update-2025:p16:1` — SECTIONONE: Jurisdictions’ Implementation of FATF Standards on VAs/VASPs (R.15) > Licensing/Registering VASPs and taking enforcement and supervision actions

> 14. Jurisdictions have continued making progress in licensing or registering VASPs, both in law and in practice. Ninety-six respondents (96 of 117) excluding those that prohibit or plan to prohibit VASPs fully report that they require VASPs to be licensed or registered. While this demonstrates a notable increase from 82 respondents that reported requiring VASPs to be licensed or registered in 2024. However, the number of respondents that report having licensed or registered a VASP in practice in 2025 demonstrates more muted progress – rising to 76 in 2025 compared to 69 in 2024. While it is positive that more respondents are implementing VASP licensing or registration requirements as part of the AML/CFT frameworks, several jurisdictions do not yet have operational licensing or registration frameworks. This may also be reflected in assessment results as only 33% of assessed jurisdictions (46 of 138) satisfactorily require VASPs to be licensed or registered (i.e., criteria 15.4 is rated met or mostly met; see Figure 1.3). This is similar to findings of the 2024 Targeted Update, which also noted assessment results may not fully reflect updates that are captured in survey responses, but the difference could also be attributed to inflated responses to the survey. 15. Still, jurisdictions report advancements in conducting supervisory inspections and taking enforcement actions or other supervisory actions against VASPs compared to 2024. This data may require further analysis to fully understand trends given the mismatch between data from survey responses and from FATF assessments, as noted above, and given some confusing survey responses. For example, some countries reported conducting an inspection but also noted that they had not licensed or registered a VASP in practice.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `fatf-va-update-2025:p17:1` — SECTIONONE: Jurisdictions’ Implementation of FATF Standards on VAs/VASPs (R.15) > Licensing/Registering VASPs and taking enforcement and supervision actions<br>80 of 96) report meeting this standard, requiring VASPs to be licensed/registered if VASPs are created (legal persons) or located (natural persons) in their jurisdictions (See Figure 1.10). More than a third of jurisdictions (37%; 35 of 96) reported taking a more extensive approach by requiring offshore VASPs (that are not created or located in their jurisdictions) to be licensed/registered if VAS…


- `fatf-va-update-2025:p16:2` — SECTIONONE: Jurisdictions’ Implementation of FATF Standards on VAs/VASPs (R.15) > Licensing/Registering VASPs and taking enforcement and supervision actions<br>For example, some countries reported conducting an inspection but also noted that they had not licensed or registered a VASP in practice. Still, trends are outlined below to indicate changes year over year. A majority of the 96 jurisdictions that reported requiring VASP licensing or registration also reported conducting supervisory inspections of VASPs (73%; 70 of 96) and taking enforcement action…


- `fatf-va-rba-2021:p46:1` — Application of the Recommendations in the Context of VAs and VASPs > Licensing or Registration<br>The place of business may also include, as one potential factor for consideration, the location of the server of the business. 127.Jurisdictions may also require VASPs that offer products and/or services to customers in, or that conduct operations from, their jurisdiction to be licensed or registered in the jurisdiction. Host jurisdictions may therefore require registration or licencing of VASPs w…


- `fatf-va-rba-2021:p45:2` — Application of the Recommendations in the Context of VAs and VASPs > Licensing or Registration<br>123.Countries should designate one or more authorities that have responsibility for licensing and/or registering VASPs. 124.The FATF Standards allow countries flexibility in applying licensing or registration to VASPs. Many countries are confronting the decision of whether to fit VASPs into an existing regime for licensing or registration or create a new one. Using an existing regime is likely to …


- `fatf-va-rba-2021:p45:3` — Application of the Recommendations in the Context of VAs and VASPs > Licensing or Registration<br>Which VASPs should be licensed or registered? 125.In accordance with INR. 15 paragraph 3, at a minimum, VASPs should be required to be licensed or registered in the jurisdiction(s) where they are created. References to creating a legal person include the incorporation of companies or any other mechanism that is used domestically to formalise the existence of a legal entity, such as registration in…


</details>


---

## q41 · eu_law · legal

**What measures must crypto-asset service providers apply to transfers to or from a self-hosted address?**


**Attendu** `eu-amld-2015-849:art19a:1` — CHAPTER II - CUSTOMER DUE DILIGENCE > SECTION 3 - Enhanced customer due diligence > Article 19a

> 1. Member States shall require crypto-asset service providers to identify and assess the risk of money laundering and terrorist financing associated with transfers of crypto-assets directed to or originating from a self-hosted address. To that end, crypto-asset service providers shall have in place internal policies, procedures and controls. Member States shall require crypto-asset service providers to apply mitigating measures commensurate with the risks identified. Those mitigating measures shall include one or more of the following: (a) taking risk-based measures to identify, and verify the identity of, the originator or beneficiary of a transfer made to or from a self-hosted address or the beneficial owner of such originator or beneficiary, including through reliance on third parties; (b) requiring additional information on the origin and destination of the transferred crypto-assets; (c) conducting enhanced ongoing monitoring of those transactions; (d) any other measure to mitigate and manage the risks of money laundering and terrorist financing as well as the risk of non-implementation and evasion of targeted financial sanctions and proliferation financing-related targeted financial sanctions. 2. By 30 December 2024, EBA shall issue guidelines to specify the measures referred to in this Article, including the criteria and means for identification and verification of the identity of the originator or beneficiary of a transfer made to or from a self-hosted address, in particular through reliance on third parties, taking into account the latest technological developments.


**Attendu** `eu-amlr-2024-1624:art40:1` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 4 - Enhanced due diligence > Article 40 - Measures to mitigate risks in relation to transactions with a self-hosted address

> 1. Crypto-asset service providers shall identify and assess the risk of money laundering and financing of terrorism associated with transfers of crypto-assets directed to or originating from a self-hosted address. To that end, crypto-asset service providers shall have in place internal policies, procedures and controls. Crypto-asset service providers shall apply mitigating measures commensurate with the risks identified. Those mitigating measures shall include one or more of the following: (a) taking risk-based measures to identify, and verify the identity of, the originator or beneficiary of a transfer made from or to a self-hosted address or beneficial owner of such originator or beneficiary, including through reliance on third parties; (b) requiring additional information on the origin and destination of the crypto-assets; (c) conducting enhanced ongoing monitoring of transactions with a self-hosted address; (d) any other measure to mitigate and manage the risks of money laundering and financing of terrorism as well as the risk of non-implementation and evasion of targeted financial sanctions. 2. By 10 July 2027, AMLA shall issue guidelines to specify the mitigating measures referred to in paragraph 1, including: (a) the criteria and means for identification and verification of the identity of the originator or beneficiary of a transfer made from or to a self-hosted address, including through reliance on third parties, taking into account the latest technological developments; (b) criteria and means for the verification of whether or not the self-hosted address is owned or controlled by a customer.


**Attendu** `eu-tfr-2023-1113:art14:3` — CHAPTER III - Obligations on crypto-asset service providers > Section 1 - Obligations on the crypto-asset service provider of the originator > Article 14 - Information accompanying transfers of crypto-assets

> In the case of a transfer of crypto-assets made to a self-hosted address, the crypto-asset service provider of the originator shall obtain and hold the information referred to in paragraphs 1 and 2 and shall ensure that the transfer of crypto-assets can be individually identified. Without prejudice to specific risk mitigating measures taken in accordance with Article 19b of Directive (EU) 2015/849, in the case of a transfer of an amount exceeding EUR 1 000 to a self-hosted address, the crypto-asset service provider of the originator shall take adequate measures to assess whether that address is owned or controlled by the originator. 6. Before transferring crypto-assets, the crypto-asset service provider of the originator shall verify the accuracy of the information referred to in paragraph 1 on the basis of documents, data or information obtained from a reliable and independent source. 7. Verification as referred to in paragraph 6 of this Article shall be deemed to have taken place where one of the following applies: (a) the identity of the originator has been verified in accordance with Article 13 of Directive (EU) 2015/849 and the information obtained pursuant to that verification has been retained in accordance with Article 40 of that Directive; (b) Article 14(5) of Directive (EU) 2015/849 applies to the originator. 8. The crypto-asset service provider of the originator shall not allow for the initiation, or execute any transfer, of crypto-assets before ensuring full compliance with this Article.


**Attendu** `eu-tfr-2023-1113:rct39:1` — Recitals

> (39) In the case of a transfer to or from a self-hosted address, the crypto-asset service provider should collect the information on both the originator and the beneficiary, usually from its client. A crypto-asset service provider should in principle not be required to verify the information on the user of the self-hosted address. Nonetheless, in the case of a transfer of an amount exceeding EUR 1 000 that is sent or received on behalf of a client of a crypto-asset service provider to or from a self-hosted address, that crypto-asset service provider should verify whether that self-hosted address is effectively owned or controlled by that client.


**Attendu** `eu-tfr-2023-1113:rct45:1` — Recitals

> (45) Crypto-asset service providers, like all obliged entities, should assess and monitor the risk related to their clients, products and delivery channels. Crypto-asset service providers should also assess the risk related to their transactions, including where performing transfers to or from self-hosted addresses. In the event that the crypto-asset service provider is or becomes aware that the information on the originator or beneficiary using the self-hosted address is inaccurate, or where the crypto-asset service provider encounters unusual or suspicious patterns of transactions or situations of higher risks of money laundering and terrorist financing associated with transfers involving self-hosted addresses, that crypto-asset service provider should implement, where appropriate, enhanced due diligence measures to manage and mitigate the risks appropriately. The crypto-asset service provider should take those circumstances into account when assessing whether a transfer of crypto-assets, or any related transaction, is unusual and whether it is to be reported to the Financial Intelligence Unit (FIU) in accordance with Directive (EU) 2015/849.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `eu-tfr-2023-1113:rct38:1` — Recitals<br>(38) Regarding transfers of crypto-assets, the requirements of this Regulation should apply to all transfers including transfers of crypto-assets to or from a self-hosted address, as long as there is a crypto-asset service provider involved.…


- `eu-tfr-2023-1113:art16:1` — CHAPTER III - Obligations on crypto-asset service providers > Section 2 - Obligations on the crypto-asset service provider of the beneficiary > Article 16 - Detection of missing information on the originator or the beneficiary<br>1. The crypto-asset service provider of the beneficiary shall implement effective procedures, including, where appropriate, monitoring after or during the transfers, in order to detect whether the information referred to in Article 14(1) and (2) on the originator and the beneficiary is included in, or follows, the transfer or batch file transfer of crypto-assets. 2. In the case of a transfer of cr…


- `eu-tfr-2023-1113:art14:2` — CHAPTER III - Obligations on crypto-asset service providers > Section 1 - Obligations on the crypto-asset service provider of the originator > Article 14 - Information accompanying transfers of crypto-assets<br>(c) the beneficiary’s crypto-asset account number, in cases where a transfer of crypto-assets is not registered on a network using DLT or similar technology; and (d) subject to the existence of the necessary field in the relevant message format, and where provided by the originator to its crypto-asset service provider, the current LEI or, in its absence, any other available equivalent official ide…


- `eu-tfr-2023-1113:art38:2` — CHAPTER X - Final provisions > Article 38 - Amendments to Directive (EU) 2015/849<br>(19) “crypto-asset service provider” means a crypto-asset service provider as defined in Article 3(1), point (15), of Regulation (EU) 2023/1114, where performing one or more crypto-asset services as defined in Article 3(1), point (16), of that Regulation, with the exception of providing advice on crypto-assets as referred to in Article 3(1), point (16)(h), of that Regulation; (d) the following poi…


- `eu-tfr-2023-1113:art3:5` — CHAPTER I - Subject matter, scope and definitions > Article 3 - Definitions<br>(17) ‘crypto-asset automated teller machines’ or ‘crypto-ATMs’ means physical or on-line electronic terminals that enable a crypto-asset service provider to perform, in particular, the activity of transfer services for crypto-assets, as referred to in Article 3(1), point (16)(j), of Regulation (EU) 2023/1114; (18) ‘distributed ledger address’ means an alphanumeric code that identifies an address o…


</details>


---

## q42 · eu_law · legal

**What information on the originator must accompany a transfer of crypto-assets?**


_Note : Added after draft error analysis (seen in system output): eu-tfr-2023-1113:rct36:1_


**Attendu** `eu-tfr-2023-1113:art14:1` — CHAPTER III - Obligations on crypto-asset service providers > Section 1 - Obligations on the crypto-asset service provider of the originator > Article 14 - Information accompanying transfers of crypto-assets

> 1. The crypto-asset service provider of the originator shall ensure that transfers of crypto-assets are accompanied by the following information on the originator: (a) the name of the originator; (b) the originator’s distributed ledger address, in cases where a transfer of crypto-assets is registered on a network using DLT or similar technology, and the crypto-asset account number of the originator, where such an account exists and is used to process the transaction; (c) the originator’s crypto-asset account number, in cases where a transfer of crypto-assets is not registered on a network using DLT or similar technology; (d) the originator’s address, including the name of the country, official personal document number and customer identification number, or, alternatively, the originator’s date and place of birth; and (e) subject to the existence of the necessary field in the relevant message format, and where provided by the originator to its crypto-asset service provider, the current LEI or, in its absence, any other available equivalent official identifier of the originator. 2. The crypto-asset service provider of the originator shall ensure that transfers of crypto-assets are accompanied by the following information on the beneficiary: (a) the name of the beneficiary; (b) the beneficiary’s distributed ledger address, in cases where a transfer of crypto-assets is registered on a network using DLT or similar technology, and the beneficiary’s crypto-asset account number, where such an account exists and is used to process the transaction;


**Attendu** `eu-tfr-2023-1113:rct36:1` — Recitals

> (36) The crypto-asset service provider of the originator should ensure that transfers of crypto-assets are accompanied by the name of the originator, the originator’s distributed ledger address, in cases where a transfer of crypto-assets is registered on a network using DLT or similar technology, the originator’s crypto-asset account number, in cases where such an account exists and is used to process the transaction, the originator’s address including the name of the country, official personal document number and customer identification number, or, alternatively, the originator’s date and place of birth, and, subject to the existence of the necessary field in the relevant message format and where provided by the originator to its crypto-asset service provider, the current LEI or, in its absence, any other available equivalent official identifier of the originator. The information should be submitted in a secure manner and in advance of, or simultaneously or concurrently with, the transfer of crypto-assets.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `eu-tfr-2023-1113:art14:2` — CHAPTER III - Obligations on crypto-asset service providers > Section 1 - Obligations on the crypto-asset service provider of the originator > Article 14 - Information accompanying transfers of crypto-assets<br>(c) the beneficiary’s crypto-asset account number, in cases where a transfer of crypto-assets is not registered on a network using DLT or similar technology; and (d) subject to the existence of the necessary field in the relevant message format, and where provided by the originator to its crypto-asset service provider, the current LEI or, in its absence, any other available equivalent official ide…


- `eu-tfr-2023-1113:art14:3` — CHAPTER III - Obligations on crypto-asset service providers > Section 1 - Obligations on the crypto-asset service provider of the originator > Article 14 - Information accompanying transfers of crypto-assets<br>In the case of a transfer of crypto-assets made to a self-hosted address, the crypto-asset service provider of the originator shall obtain and hold the information referred to in paragraphs 1 and 2 and shall ensure that the transfer of crypto-assets can be individually identified. Without prejudice to specific risk mitigating measures taken in accordance with Article 19b of Directive (EU) 2015/849…


- `eu-tfr-2023-1113:rct41:1` — Recitals<br>(41) As regards batch file transfers of crypto-assets, the submission of information on the originator and beneficiary in batches should be accepted, as long as that submission occurs immediately and securely. It should not be permitted to submit the required information after the transfer, as submission must occur before or at the moment the transaction is completed, and crypto-asset service prov…


- `eu-tfr-2023-1113:art21:1` — CHAPTER III - Obligations on crypto-asset service providers > Section 3 - Obligations on intermediary crypto-asset service providers > Article 21 - Transfers of crypto-assets with missing information on the originator or the beneficiary<br>1. The intermediary crypto-asset service provider shall establish effective risk-based procedures, including procedures based on the risk-sensitive basis referred to in Article 13 of Directive (EU) 2015/849, for determining whether to execute, reject, return or suspend a transfer of crypto-assets lacking the required information on the originator and the beneficiary and for taking the appropriate …


- `eu-tfr-2023-1113:rct37:1` — Recitals<br>(37) The crypto-asset service provider of the originator should also ensure that transfers of crypto-assets are accompanied by the name of the beneficiary, the beneficiary’s distributed ledger address, in cases where a transfer of crypto-assets is registered on a network using DLT or similar technology, the beneficiary’s account number, in cases where such an account exists and is used to process …


</details>


---

## q43 · eu_law · legal

**What must the crypto-asset service provider of the beneficiary do when originator or beneficiary information is missing or incomplete?**


_Note : Added after draft error analysis (seen in system output): eu-tfr-2023-1113:rct43:1_


**Attendu** `eu-tfr-2023-1113:art16:1` — CHAPTER III - Obligations on crypto-asset service providers > Section 2 - Obligations on the crypto-asset service provider of the beneficiary > Article 16 - Detection of missing information on the originator or the beneficiary

> 1. The crypto-asset service provider of the beneficiary shall implement effective procedures, including, where appropriate, monitoring after or during the transfers, in order to detect whether the information referred to in Article 14(1) and (2) on the originator and the beneficiary is included in, or follows, the transfer or batch file transfer of crypto-assets. 2. In the case of a transfer of crypto-assets made from a self-hosted address, the crypto-asset service provider of the beneficiary shall obtain and hold the information referred to in Article 14(1) and (2) and shall ensure that the transfer of crypto-assets can be individually identified. Without prejudice to specific risk mitigating measures taken in accordance with Article 19b of Directive (EU) 2015/849, in the case of a transfer of an amount exceeding EUR 1 000 from a self-hosted address, the crypto-asset service provider of the beneficiary shall take adequate measures to assess whether that address is owned or controlled by the beneficiary. 3. Before making the crypto-assets available to the beneficiary, the crypto-asset service provider of the beneficiary shall verify the accuracy of the information on the beneficiary referred to in Article 14(2) on the basis of documents, data or information obtained from a reliable and independent source. 4. Verification as referred to in paragraphs 2 and 3 of this Article shall be deemed to have taken place where one of the following applies:


**Attendu** `eu-tfr-2023-1113:art17:1` — CHAPTER III - Obligations on crypto-asset service providers > Section 2 - Obligations on the crypto-asset service provider of the beneficiary > Article 17 - Transfers of crypto-assets with missing or incomplete information on the originator or the beneficiary

> 1. The crypto-asset service provider of the beneficiary shall implement effective risk-based procedures, including procedures based on the risk-sensitive basis referred to in Article 13 of Directive (EU) 2015/849, for determining whether to execute, reject, return or suspend a transfer of crypto-assets lacking the required complete information on the originator and the beneficiary and for taking the appropriate follow-up action. Where the crypto-asset service provider of the beneficiary becomes aware that the information referred to in Article 14(1) or (2), or in Article 15, is missing or incomplete, that crypto-asset service provider shall, on a risk-sensitive basis and without undue delay: (a) reject the transfer or return the transferred crypto-assets to the originator’s crypto-asset account; or (b) request the required information on the originator and the beneficiary before making the crypto-assets available to the beneficiary. 2. Where a crypto-asset service provider repeatedly fails to provide the required information on the originator or the beneficiary, the crypto-asset service provider of the beneficiary shall: (a) take steps, which may initially include the issuing of warnings and setting of deadlines, before proceeding to a rejection, restriction or termination in accordance with point (b) if the required information is still not provided; or (b) directly reject any future transfers of crypto-assets to or from, or restrict or terminate its business relationship with, that crypto-asset service provider.


**Attendu** `eu-tfr-2023-1113:art17:2` — CHAPTER III - Obligations on crypto-asset service providers > Section 2 - Obligations on the crypto-asset service provider of the beneficiary > Article 17 - Transfers of crypto-assets with missing or incomplete information on the originator or the beneficiary

> The crypto-asset service provider of the beneficiary shall report that failure, and the steps taken, to the competent authority responsible for monitoring compliance with anti-money laundering and counter-terrorist financing provisions.


**Attendu** `eu-tfr-2023-1113:art18:1` — CHAPTER III - Obligations on crypto-asset service providers > Section 2 - Obligations on the crypto-asset service provider of the beneficiary > Article 18 - Assessment and reporting

> The crypto-asset service provider of the beneficiary shall take into account missing or incomplete information on the originator or the beneficiary as a factor when assessing whether a transfer of crypto-assets, or any related transaction, is suspicious and whether it is to be reported to the FIU in accordance with Directive (EU) 2015/849.


**Attendu** `eu-tfr-2023-1113:rct43:1` — Recitals

> (43) As regards transfers of crypto-assets, the crypto-asset service provider of the beneficiary should implement effective procedures to detect whether the information on the originator or beneficiary is missing or incomplete. Those procedures should include, where appropriate, monitoring after or during the transfers. It should not be required that the information is attached directly to the transfer of crypto-assets itself, as long as it is submitted in advance of, or simultaneously or concurrently with, the transfer of crypto-assets, and is available upon request to appropriate authorities.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `eu-tfr-2023-1113:art21:2` — CHAPTER III - Obligations on crypto-asset service providers > Section 3 - Obligations on intermediary crypto-asset service providers > Article 21 - Transfers of crypto-assets with missing information on the originator or the beneficiary<br>2. Where the crypto-asset service provider repeatedly fails to provide the required information on the originator or the beneficiary, the intermediary crypto-asset service provider shall: (a) take steps, which may initially include the issuing of warnings and setting of deadlines, before proceeding to a rejection, restriction or termination in accordance with point (b) if the required information …


- `eu-tfr-2023-1113:art21:1` — CHAPTER III - Obligations on crypto-asset service providers > Section 3 - Obligations on intermediary crypto-asset service providers > Article 21 - Transfers of crypto-assets with missing information on the originator or the beneficiary<br>1. The intermediary crypto-asset service provider shall establish effective risk-based procedures, including procedures based on the risk-sensitive basis referred to in Article 13 of Directive (EU) 2015/849, for determining whether to execute, reject, return or suspend a transfer of crypto-assets lacking the required information on the originator and the beneficiary and for taking the appropriate …


- `eu-tfr-2023-1113:art20:1` — CHAPTER III - Obligations on crypto-asset service providers > Section 3 - Obligations on intermediary crypto-asset service providers > Article 20 - Detection of missing information on the originator or the beneficiary<br>The intermediary crypto-asset service provider shall implement effective procedures, including, where appropriate, monitoring after or during the transfers, in order to detect whether the information on the originator or the beneficiary referred to in Article 14(1), points (a), (b) and (c), and Article 14(2), points (a), (b) and (c), has been submitted previously, simultaneously or concurrently wi…


- `eu-tfr-2023-1113:art16:2` — CHAPTER III - Obligations on crypto-asset service providers > Section 2 - Obligations on the crypto-asset service provider of the beneficiary > Article 16 - Detection of missing information on the originator or the beneficiary<br>4. Verification as referred to in paragraphs 2 and 3 of this Article shall be deemed to have taken place where one of the following applies: (a) the identity of the beneficiary has been verified in accordance with Article 13 of Directive (EU) 2015/849 and the information obtained pursuant to that verification has been retained in accordance with Article 40 of that Directive; (b) Article 14(5) of D…


- `eu-tfr-2023-1113:rct28:1` — Recitals<br>(28) Payment service providers and crypto-asset service providers should ensure that the information on the payer and the payee or on the originator and the beneficiary is not missing or incomplete.…


</details>


---

## q44 · eu_law · legal

**What customer due diligence measures must obliged entities apply under the AMLR?**


**Attendu** `eu-amlr-2024-1624:art20:1` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 1 - General provisions > Article 20 - Customer due diligence measures

> 1. For the purpose of conducting customer due diligence, obliged entities shall apply all of the following measures: (a) identifying the customer and verifying the customer’s identity; (b) identifying the beneficial owners and taking reasonable measures to verify their identity so that the obliged entity is satisfied that it knows who the beneficial owner is and that it understands the ownership and control structure of the customer; (c) assessing and, as appropriate, obtaining information on and understanding the purpose and intended nature of the business relationship or the occasional transactions; (d) verifying whether the customer or the beneficial owners are subject to targeted financial sanctions, and, in the case of a customer or party to a legal arrangement who is a legal entity, whether natural or legal persons subject to targeted financial sanctions control the legal entity or have more than 50 % of the proprietary rights of that legal entity or majority interest in it, whether individually or collectively; (e) assessing and, as appropriate, obtaining information on the nature of the customers’ business, including, in the case of undertakings, whether they carry out activities, or of their employment or occupation; (f) conducting ongoing monitoring of the business relationship including scrutiny of transactions undertaken throughout the course of the business relationship to ensure that the transactions being conducted are consistent with the obliged entity’s knowledge of the customer, the business and risk profile, including where necessary the source of funds; (g) determining whether the customer, the beneficial owner of the customer and, where relevant, the person on whose behalf or for the benefit of whom a transaction or activity is being carried out is a politically exposed person, a family member or person known to be a close associate;


**Attendu** `eu-amlr-2024-1624:art20:2` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 1 - General provisions > Article 20 - Customer due diligence measures

> (g) determining whether the customer, the beneficial owner of the customer and, where relevant, the person on whose behalf or for the benefit of whom a transaction or activity is being carried out is a politically exposed person, a family member or person known to be a close associate; (h) where a transaction or activity is being conducted on behalf of or for the benefit of natural persons other than the customer, identifying and verifying the identity of those natural persons; (i) verifying that any person purporting to act on behalf of the customer is so authorised and identify and verify their identity. 2. Obliged entities shall determine the extent of the measures referred to in paragraph 1 on the basis of an individual analysis of the risks of money laundering and terrorist financing having regard to the specific characteristics of the client and of the business relationship or occasional transaction, and taking into account the business-wide risk assessment by the obliged entity pursuant to Article 10 and the money laundering and terrorist financing variables set out in Annex I as well as the risk factors set out in Annexes II and III. Where obliged entities identify an increased risk of money laundering or terrorist financing they shall apply enhanced due diligence measures pursuant to Section 4 of this Chapter. Where situations of lower risk are identified, obliged entities may apply simplified due diligence measures pursuant to Section 3 of this Chapter. 3. By 10 July 2026, AMLA shall issue guidelines on the risk variables and risk factors to be taken into account by obliged entities when entering into business relationships or carrying out occasional transactions. 4. Obliged entities shall at all times be able to demonstrate to their supervisors that the measures taken are appropriate in view of the risks of money laundering and terrorist financing that have been identified.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `eu-amlr-2024-1624:art21:2` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 1 - General provisions > Article 21 - Inability to comply with the requirement to apply customer due diligence measures<br>The first subparagraph shall not apply when the obliged entities referred to therein: (a) take part in money laundering, its predicate offences or terrorist financing; (b) provide legal advice for the purposes of money laundering, its predicate offences or terrorist financing; or (c) know that the client is seeking legal advice for the purposes of money laundering, its predicate offences or terror…


- `eu-amlr-2024-1624:rct78:1` — Recitals<br>(78) In low risk situations, obliged entities should be able to apply simplified due diligence measures. That does not equate to an exemption or absence of customer due diligence measures. It rather consists of a simplified or reduced set of scrutiny measures, which should however address all components of the standard due diligence procedure. In line with the risk-based approach, obliged entities…


- `eu-amld-2015-849:art15:1` — CHAPTER II - CUSTOMER DUE DILIGENCE > SECTION 2 - Simplified customer due diligence > Article 15<br>1. Where a Member State or an obliged entity identifies areas of lower risk, that Member State may allow obliged entities to apply simplified customer due diligence measures. 2. Before applying simplified customer due diligence measures, obliged entities shall ascertain that the business relationship or the transaction presents a lower degree of risk. 3. Member States shall ensure that obliged ent…


- `eu-amlr-2024-1624:rct59:1` — Recitals<br>(59) Obliged entities should not be required to apply due diligence measures on customers carrying out occasional or linked transactions below a certain value, unless there is suspicion of money laundering or terrorist financing. Whereas the EUR 10 000, or the equivalent in national currency, threshold applies to most occasional transactions, obliged entities which operate in sectors or carry out …


- `eu-amlr-2024-1624:art19:1` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 1 - General provisions > Article 19 - Application of customer due diligence measures<br>1. Obliged entities shall apply customer due diligence measures in any of the following circumstances: (a) when establishing a business relationship; (b) when carrying out an occasional transaction of a value of at least EUR 10 000, or the equivalent in national currency, whether that transaction is carried out in a single operation or through linked transactions, or a lower value laid down pursua…


</details>


---

## q45 · eu_law · legal

**In which circumstances must obliged entities apply customer due diligence?**


_Note : Added after draft error analysis (seen in system output): eu-amlr-2024-1624:rct59:1_


**Attendu** `eu-amlr-2024-1624:art19:1` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 1 - General provisions > Article 19 - Application of customer due diligence measures

> 1. Obliged entities shall apply customer due diligence measures in any of the following circumstances: (a) when establishing a business relationship; (b) when carrying out an occasional transaction of a value of at least EUR 10 000, or the equivalent in national currency, whether that transaction is carried out in a single operation or through linked transactions, or a lower value laid down pursuant to paragraph 9; (c) when participating in the creation of a legal entity, the setting up of a legal arrangement or, for the obliged entities referred to in Article 3, points (3) (a), (b) or (c), in the transfer of ownership of a legal entity, irrespective of the value of the transaction; (d) when there is a suspicion of money laundering or terrorist financing, regardless of any derogation, exemption or threshold; (e) when there are doubts about the veracity or adequacy of previously obtained customer identification data; (f) when there are doubts as to whether the person they interact with is the customer or person authorised to act on behalf of the customer. 2. In addition to the circumstances referred to in paragraph 1, credit institutions and financial institutions, with the exception of crypto-asset service providers, shall apply customer due diligence measures when initiating or executing an occasional transaction that constitutes a transfer of funds as defined in Article 3, point (9), of Regulation (EU) 2023/1113, that amounts to a value of at least EUR 1 000, or the equivalent in national currency, whether that transaction is carried out in a single operation or through linked transactions. 3.


**Attendu** `eu-amlr-2024-1624:art19:2` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 1 - General provisions > Article 19 - Application of customer due diligence measures

> 3. By way of derogation from paragraph 1, point (b), crypto-asset service providers shall: (a) apply customer due diligence measures when carrying out an occasional transaction that amounts to a value of at least EUR 1 000, or the equivalent in national currency, whether the transaction is carried out in a single operation or through linked transactions; (b) apply at least customer due diligence measures referred to in Article 20(1), point (a), when carrying out an occasional transaction where the value is below EUR 1 000, or the equivalent in national currency, whether the transaction is carried out in a single operation or through linked transactions. 4. By way of derogation from paragraph 1, point (b), obliged entities shall apply at least customer due diligence measures referred to in Article 20(1), point (a), when carrying out an occasional transaction in cash amounting to a value of at least EUR 3 000, or the equivalent in national currency, whether the transaction is carried out in a single operation or through linked transactions. The first subparagraph of this paragraph shall not apply where Member States have in place, pursuant to Article 80(2) and (3), a limit to large cash payments of EUR 3 000 or less, or the equivalent in national currency, except in the cases covered by paragraph 4, point (b) of that Article. 5.


**Attendu** `eu-amld-2015-849:art11:1` — CHAPTER II - CUSTOMER DUE DILIGENCE > SECTION 1 - General provisions > Article 11

> Member States shall ensure that obliged entities apply customer due diligence measures in the following circumstances: (a) when establishing a business relationship; (b) when carrying out an occasional transaction that: (i) amounts to EUR 15 000 or more, whether that transaction is carried out in a single operation or in several operations which appear to be linked; or (ii) constitutes a transfer of funds, as defined in point (9) of Article 3 of Regulation (EU) 2015/847 of the European Parliament and of the Council, exceeding EUR 1 000; (c) in the case of persons trading in goods, when carrying out occasional transactions in cash amounting to EUR 10 000 or more, whether the transaction is carried out in a single operation or in several operations which appear to be linked; (d) for providers of gambling services, upon the collection of winnings, the wagering of a stake, or both, when carrying out transactions amounting to EUR 2 000 or more, whether the transaction is carried out in a single operation or in several operations which appear to be linked; (e) when there is a suspicion of money laundering or terrorist financing, regardless of any derogation, exemption or threshold; (f) when there are doubts about the veracity or adequacy of previously obtained customer identification data.


**Attendu** `eu-amlr-2024-1624:rct59:1` — Recitals

> (59) Obliged entities should not be required to apply due diligence measures on customers carrying out occasional or linked transactions below a certain value, unless there is suspicion of money laundering or terrorist financing. Whereas the EUR 10 000, or the equivalent in national currency, threshold applies to most occasional transactions, obliged entities which operate in sectors or carry out transactions that present a higher risk of money laundering and terrorist financing should be required to apply customer due diligence measures for transactions with lower thresholds. To identify the sectors or transactions as well as the adequate thresholds for those sectors or transactions, AMLA should develop dedicated draft regulatory technical standards.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `eu-amld-2015-849:art14:2` — CHAPTER II - CUSTOMER DUE DILIGENCE > SECTION 1 - General provisions > Article 14<br>4. Member States shall require that, where an obliged entity is unable to comply with the customer due diligence requirements laid down in point (a), (b) or (c) of the first subparagraph of Article 13(1), it shall not carry out a transaction through a bank account, establish a business relationship or carry out the transaction, and shall terminate the business relationship and consider making a su…


- `eu-amlr-2024-1624:art21:1` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 1 - General provisions > Article 21 - Inability to comply with the requirement to apply customer due diligence measures<br>1. Where an obliged entity is unable to comply with the requirement to apply customer due diligence measures laid down in Article 20(1), it shall refrain from carrying out a transaction or establishing a business relationship, and shall terminate the business relationship and consider reporting a suspicious transaction to the FIU in relation to the customer in accordance with Article 69. The termi…


- `eu-amlr-2024-1624:art21:2` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 1 - General provisions > Article 21 - Inability to comply with the requirement to apply customer due diligence measures<br>The first subparagraph shall not apply when the obliged entities referred to therein: (a) take part in money laundering, its predicate offences or terrorist financing; (b) provide legal advice for the purposes of money laundering, its predicate offences or terrorist financing; or (c) know that the client is seeking legal advice for the purposes of money laundering, its predicate offences or terror…


- `eu-amlr-2024-1624:art19:3` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 1 - General provisions > Article 19 - Application of customer due diligence measures<br>5. In addition to the circumstances referred to in paragraph 1, providers of gambling services shall apply customer due diligence measures upon the collection of winnings, the wagering of a stake, or both, when carrying out transactions amounting to at least EUR 2 000 or the equivalent in national currency, whether the transaction is carried out in a single operation or through linked transactions…


- `eu-amlr-2024-1624:art48:1` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 6 - Reliance on customer due diligence performed by other obliged entities > Article 48 - General provisions relating to reliance on other obliged entities<br>1. Obliged entities may rely on other obliged entities, whether located in a Member State or in a third country, to meet the customer due diligence requirements laid down in Article 20(1), points (a), (b) and (c), provided that: (a) the other obliged entities apply customer due diligence requirements and record-keeping requirements laid down in this Regulation, or equivalent when the other obliged…


</details>


---

## q46 · eu_law · legal

**Which factors indicate a potentially higher risk of money laundering?**


**Attendu** `eu-amld-2015-849:anxIII:1` — ANNEX III

> The following is a non-exhaustive list of factors and types of evidence of potentially higher risk referred to in Article 18(3): (1) Customer risk factors: (a) the business relationship is conducted in unusual circumstances; (b) customers that are resident in geographical areas of higher risk as set out in point (3); (c) legal persons or arrangements that are personal asset-holding vehicles; (d) companies that have nominee shareholders or shares in bearer form; (e) businesses that are cash-intensive; (f) the ownership structure of the company appears unusual or excessively complex given the nature of the company's business; (g) customer is a third country national who applies for residence rights or citizenship in the Member State in exchange of capital transfers, purchase of property or government bonds, or investment in corporate entities in that Member State. (2) Product, service, transaction or delivery channel risk factors: (a) private banking; (b) products or transactions that might favour anonymity; (c) non-face-to-face business relationships or transactions, without certain safeguards, such as electronic identification means, relevant trust services as defined in Regulation (EU) No 910/2014 or any other secure, remote or electronic, identification process regulated, recognised, approved or accepted by the relevant national authorities; (d) payment received from unknown or unassociated third parties; (e) new products and new business practices, including new delivery mechanism, and the use of new or developing technologies for both new and pre-existing products;


**Attendu** `eu-amld-2015-849:anxIII:2` — ANNEX III

> (d) payment received from unknown or unassociated third parties; (e) new products and new business practices, including new delivery mechanism, and the use of new or developing technologies for both new and pre-existing products; (f) transactions related to oil, arms, precious metals, tobacco products, cultural artefacts and other items of archaeological, historical, cultural and religious importance, or of rare scientific value, as well as ivory and protected species. (3) Geographical risk factors: (a) without prejudice to Article 9, countries identified by credible sources, such as mutual evaluations, detailed assessment reports or published follow-up reports, as not having effective AML/CFT systems; (b) countries identified by credible sources as having significant levels of corruption or other criminal activity; (c) countries subject to sanctions, embargos or similar measures issued by, for example, the Union or the United Nations; (d) countries providing funding or support for terrorist activities, or that have designated terrorist organisations operating within their country.


**Attendu** `eu-amlr-2024-1624:anxIII:1` — ANNEX III - Higher risk factors

> The following is a non-exhaustive list of factors and types of evidence of potentially higher risk referred to in Article 20: (1) Customer risk factors: (a) the business relationship or occasional transaction is conducted in unusual circumstances; (b) customers that are resident in geographical areas of higher risk as set out in point (3); (c) legal persons or legal arrangements that are personal asset-holding vehicles; (d) corporate entities that have nominee shareholders or shares in bearer form; (e) businesses that are cash-intensive; (f) the ownership structure of the company appears unusual or excessively complex given the nature of the company’s business; (g) customer is a third-country national who applies for residence rights in a Member State in exchange of any kind of investment, including capital transfers, purchase or renting of property, investment in government bonds, investment in corporate entities, donation or endowment of an activity contributing to the public good and contributions to the state budget; (h) customer is a legal entity or arrangement created or set up in a jurisdiction in which it has no real economic activity, substantial economic presence or apparent economic rationale; (i) customer is directly or indirectly owned by one or several entities or arrangements under point (h); (2) Product, service, transaction or delivery channel risk factors: (a) private banking; (b) products or transactions that might favour anonymity; (c) payment received from unknown or unassociated third parties; (d) new products and new business practices, including new delivery mechanism, and the use of new or developing technologies for both new and pre-existing products;


**Attendu** `eu-amlr-2024-1624:anxIII:2` — ANNEX III - Higher risk factors

> (b) products or transactions that might favour anonymity; (c) payment received from unknown or unassociated third parties; (d) new products and new business practices, including new delivery mechanism, and the use of new or developing technologies for both new and pre-existing products; (e) transactions related to oil, arms, precious metals or stones, tobacco products, cultural artefacts and other items of archaeological, historical, cultural and religious importance, or of rare scientific value, as well as ivory and protected species; (3) Geographical risk factors: (a) third countries subject to increased monitoring or otherwise identified by the FATF due to the compliance weaknesses in their AML/CFT systems; (b) third countries identified by credible sources / acknowledged processes, such as mutual evaluations, detailed assessment reports or published follow-up reports, as not having effective AML/CFT systems; (c) third countries identified by credible sources / acknowledged processes as having significant levels of corruption or other criminal activity; (d) third countries subject to sanctions, embargos or similar measures issued by, for example, the Union or the UN; (e) third countries providing funding or support for terrorist activities, or that have designated terrorist organisations operating within their country; (f) third countries identified by credible sources or pursuant to acknowledged processes as enabling financial secrecy by: (i) posing barriers to the cooperation and exchange of information with other jurisdictions; (ii) having strict corporate or banking secrecy laws which prevent institutions and their employees from providing customer information to competent authorities, including through fines and penalties;


**Attendu** `eu-amlr-2024-1624:anxIII:3` — ANNEX III - Higher risk factors

> (i) posing barriers to the cooperation and exchange of information with other jurisdictions; (ii) having strict corporate or banking secrecy laws which prevent institutions and their employees from providing customer information to competent authorities, including through fines and penalties; (iii) having weak controls for the creation of legal entities or setting up of legal arrangements; or (iv) not requiring beneficial ownership information to be recorded or held in a central database or register.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `eu-amld-2015-849:anxII:1` — ANNEX II<br>The following is a non-exhaustive list of factors and types of evidence of potentially lower risk referred to in Article 16: (1) Customer risk factors: (a) public companies listed on a stock exchange and subject to disclosure requirements (either by stock exchange rules or through law or enforceable means), which impose requirements to ensure adequate transparency of beneficial ownership; (b) publ…


- `fatf-va-rba-2021:p52:1` — Application of the Recommendations in the Context of VAs and VASPs > Preventive Measures<br>Indicators of higher risk include: a.Countries or geographic areas identified by credible sources as providing funding or support for terrorist activities or that have designated terrorist organisations operating within them; b.Countries identified by credible sources as having significant levels of organized crime, corruption, or other criminal activity, including source or transit countries for …


- `fatf-pml-2018:p13:2` — SECTION II: CHARACTERISTICS OF PROFESSIONAL MONEY LAUNDERING > Commissions / Fees<br>A number of different and overlapping factors affect the fee paid to PMLs or the commission they receive for their services. The fee will often depend on the complexity of the scheme, methods used and knowledge of the predicate offence. The rate may change based on the level of risk that PMLs assume. For example, commission rates are often influenced by the countries or regions involved in the sch…


- `fatf-va-rba-2021:p18:1` — PART TWO: SCOPE OF FATF STANDARDS > Initial Risk Assessment<br>These factors in VA financial activities or operations may indicate higher ML/TF risks, and thus may require appropriate risk mitigating measures to identify or combat relevant illicit activities such as the use of strong digital identity solutions. Similarly, VA products or services that facilitate pseudonymous or anonymityenhanced transactions also pose higher ML/TF risks, particularly if they i…


- `eu-amlr-2024-1624:anxII:1` — ANNEX II - Lower risk factors<br>The following is a non-exhaustive list of factors and types of evidence of potentially lower risk referred to in Article 20: (1) Customer risk factors: (a) public companies listed on a stock exchange and subject to disclosure requirements (either by stock exchange rules or through law or enforceable means), which impose requirements to ensure adequate transparency of beneficial ownership; (b) publ…


</details>


---

## q47 · eu_law · legal

**What measures apply to business relationships with politically exposed persons?**


**Attendu** `eu-amld-2015-849:art20:1` — CHAPTER II - CUSTOMER DUE DILIGENCE > SECTION 3 - Enhanced customer due diligence > Article 20

> With respect to transactions or business relationships with politically exposed persons, Member States shall, in addition to the customer due diligence measures laid down in Article 13, require obliged entities to: (a) have in place appropriate risk management systems, including risk-based procedures, to determine whether the customer or the beneficial owner of the customer is a politically exposed person; (b) apply the following measures in cases of business relationships with politically exposed persons: (i) obtain senior management approval for establishing or continuing business relationships with such persons; (ii) take adequate measures to establish the source of wealth and source of funds that are involved in business relationships or transactions with such persons; (iii) conduct enhanced, ongoing monitoring of those business relationships.


**Attendu** `eu-amlr-2024-1624:art42:1` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 4 - Enhanced due diligence > Article 42 - Specific provisions regarding politically exposed persons

> 1. In addition to the customer due diligence measures laid down in Article 20, obliged entities shall apply the following measures with respect to occasional transactions or business relationships with politically exposed persons: (a) obtain senior management approval for carrying out occasional transactions or for establishing or continuing business relationships with politically exposed persons; (b) take adequate measures to establish the source of wealth and source of funds that are involved in business relationships or occasional transactions with politically exposed persons; (c) conduct enhanced, ongoing monitoring of those business relationships. 2. By 10 July 2027, AMLA shall issue guidelines on the following matters: (a) the criteria for the identification of persons known to be close associates; (b) the level of risk associated with a particular category of politically exposed person, family member or person known to be a close associate, including guidance on how such risks are to be assessed where the person is no longer entrusted with a prominent public function for the purposes of Article 45.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `eu-amlr-2024-1624:rct90:1` — Recitals<br>(90) Relationships with individuals who hold or who have held important public functions, within the Union or internationally, and in particular individuals from countries where corruption is widespread, could expose the financial sector to significant reputational and legal risks. The international effort to combat corruption also justifies the need to pay particular attention to such persons and…


- `eu-amlr-2024-1624:rct96:1` — Recitals<br>(96) Close private and professional relationships might be abused for money laundering and terrorist financing purposes. For that reason, measures concerning politically exposed persons should also apply to their family members and persons known to be close associates. Properly identifying family members and persons known to be close associates might depend on the socio-economic and cultural struc…


- `eu-amlr-2024-1624:art45:1` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 4 - Enhanced due diligence > Article 45 - Measures for persons who cease to be politically exposed persons<br>1. Where a politically exposed person is no longer entrusted with a prominent public function by the Union, a Member State, third country or an international organisation, obliged entities shall take into account the continuing risk posed by that person, as a result of his or her former function, in their assessment of money laundering and terrorist financing risks in accordance with Article 20. 2…


- `eu-amlr-2024-1624:rct98:1` — Recitals<br>(98) The requirements relating to politically exposed persons, their family members and persons known to be close associates are of a preventive and not criminal nature, and should not be interpreted as implying that politically exposed persons, their family members or close associates are involved in criminal activity. Refusing a business relationship with a person simply on the basis of a determ…


- `eu-amlr-2024-1624:art46:1` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 4 - Enhanced due diligence > Article 46 - Family members and persons known to be close associates of politically exposed persons<br>The measures referred to in Articles 42, 44 and 45 shall also apply to family members or persons known to be close associates of politically exposed persons.…


</details>


---

## q48 · eu_law · legal

**What enhanced due diligence applies to transactions involving high-risk third countries?**


**Attendu** `eu-amld-2015-849:art18a:1` — CHAPTER II - CUSTOMER DUE DILIGENCE > SECTION 3 - Enhanced customer due diligence > Article 18a

> 1. With respect to business relationships or transactions involving high-risk third countries identified pursuant to Article 9(2), Member States shall require obliged entities to apply the following enhanced customer due diligence measures: (a) obtaining additional information on the customer and on the beneficial owner(s); (b) obtaining additional information on the intended nature of the business relationship; (c) obtaining information on the source of funds and source of wealth of the customer and of the beneficial owner(s); (d) obtaining information on the reasons for the intended or performed transactions; (e) obtaining the approval of senior management for establishing or continuing the business relationship; (f) conducting enhanced monitoring of the business relationship by increasing the number and timing of controls applied, and selecting patterns of transactions that need further examination. Member States may require obliged entities to ensure, where applicable, that the first payment be carried out through an account in the customer’s name with a credit institution subject to customer due diligence standards that are not less robust than those laid down in this Directive. 2. In addition to the measures provided in paragraph 1 and in compliance with the Union’s international obligations, Member States shall require obliged entities to apply, where applicable, one or more additional mitigating measures to persons and legal entities carrying out transactions involving high-risk third countries identified pursuant to Article 9(2). Those measures shall consist of one or more of the following: (a) the application of additional elements of enhanced due diligence; (b) the introduction of enhanced relevant reporting mechanisms or systematic reporting of financial transactions;


**Attendu** `eu-amld-2015-849:art18a:2` — CHAPTER II - CUSTOMER DUE DILIGENCE > SECTION 3 - Enhanced customer due diligence > Article 18a

> Those measures shall consist of one or more of the following: (a) the application of additional elements of enhanced due diligence; (b) the introduction of enhanced relevant reporting mechanisms or systematic reporting of financial transactions; (c) the limitation of business relationships or transactions with natural persons or legal entities from the third countries identified as high risk countries pursuant to Article 9(2). 3. In addition to the measures provided in paragraph 1, Member States shall apply, where applicable, one or several of the following measures with regard to high-risk third countries identified pursuant to Article 9(2) in compliance with the Union’s international obligations: (a) refusing the establishment of subsidiaries or branches or representative offices of obliged entities from the country concerned, or otherwise taking into account the fact that the relevant obliged entity is from a country that does not have adequate AML/CFT regimes; (b) prohibiting obliged entities from establishing branches or representative offices in the country concerned, or otherwise taking into account the fact that the relevant branch or representative office would be in a country that does not have adequate AML/CFT regimes; (c) requiring increased supervisory examination or increased external audit requirements for branches and subsidiaries of obliged entities located in the country concerned; (d) requiring increased external audit requirements for financial groups with respect to any of their branches and subsidiaries located in the country concerned; (e) requiring credit and financial institutions to review and amend, or if necessary terminate, correspondent relationships with respondent institutions in the country concerned. 4.


**Attendu** `eu-amlr-2024-1624:art29:2` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 2 - Third-country policy and money laundering and terrorist financing threats from outside the Union > Article 29 - Identification of third countries with significant strategic deficiencies in their national AML/CFT regimes

> 4. Where a third country is identified in accordance with the criteria referred to in paragraph 2, obliged entities shall apply enhanced due diligence measures listed in Article 34(4) with respect to the business relationships or occasional transactions involving natural or legal persons from that third country. 5. The delegated act referred to in paragraph 2 shall identify among the countermeasures listed in Article 35 the specific countermeasures mitigating specific risks stemming from each high-risk third country. 6. Where a Member State identifies a specific money laundering or terrorist financing risk posed by a third country that the Commission has identified in accordance with the criteria referred to in paragraph 2 which is not addressed by the countermeasures referred to in paragraph 5, it may require obliged entities established in its territory to apply specific additional countermeasures to mitigate the specific risks stemming from that third country. The risk identified and the corresponding countermeasures shall be notified to the Commission within 5 days of the countermeasures being applied. 7. The Commission shall review the delegated acts referred to in paragraph 2 on a regular basis to ensure that the specific countermeasures identified pursuant to paragraph 5 take account of the changes in the AML/CFT framework of the third country and are proportionate and adequate to the risks. Upon receiving a notification pursuant to paragraph 6, the Commission shall assess the information received to determine whether country-specific risks affect the integrity of the Union’s internal market. Where appropriate, the Commission shall review the delegated acts referred to in paragraph 2, by adding the necessary countermeasures to mitigate those additional risks.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `eu-amlr-2024-1624:rct85:1` — Recitals<br>(85) Compliance weaknesses in both the legal and institutional AML/CFT framework and its implementation in third countries which are subject to ‘increased monitoring’ by the FATF are susceptible to be exploited by criminals. This is likely to represent a risk for the Union’s financial system, and that risk needs to be managed and mitigated. The commitment of those third countries to address identi…


- `eu-amlr-2024-1624:art30:2` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 2 - Third-country policy and money laundering and terrorist financing threats from outside the Union > Article 30 - Identification of third countries with compliance weaknesses in their national AML/CFT regimes<br>4. The delegated act referred to in paragraph 2 shall identify the specific enhanced due diligence measures among those listed in Article 34(4), that obliged entities shall apply to mitigate risks related to business relationships or occasional transactions involving natural or legal persons from that third country. 5. The Commission shall review the delegated acts referred to in paragraph 2 on a …


- `eu-amld-2015-849:art18:1` — CHAPTER II - CUSTOMER DUE DILIGENCE > SECTION 3 - Enhanced customer due diligence > Article 18<br>1. In the cases referred to in Articles 18a to 24, as well as in other cases of higher risk that are identified by Member States or obliged entities, Member States shall require obliged entities to apply enhanced customer due diligence measures to manage and mitigate those risks appropriately. nhanced customer due diligence measures need not be invoked automatically with respect to branches or maj…


- `eu-amlr-2024-1624:art35:1` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 4 - Enhanced due diligence > Article 35 - Countermeasures to mitigate money laundering and terrorist financing threats from outside the Union<br>For the purposes of Articles 29 and 31, the Commission may choose from among the following countermeasures: (a) countermeasures that obliged entities are to apply to persons and legal entities involving high-risk third countries and, where relevant, other countries posing a threat to the Union’s financial system consisting in: (i) the application of additional elements of enhanced due diligence; (…


- `eu-amlr-2024-1624:art29:1` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 2 - Third-country policy and money laundering and terrorist financing threats from outside the Union > Article 29 - Identification of third countries with significant strategic deficiencies in their national AML/CFT regimes<br>1. Third countries with significant strategic deficiencies in their national AML/CFT regimes shall be identified by the Commission and designated as ‘high-risk third countries’. 2. In order to identify third countries as referred to in paragraph 1 of this Article, the Commission is empowered to adopt delegated acts in accordance with Article 85 to supplement this Regulation, where: (a) significant…


</details>


---

## q49 · eu_law · legal

**When and how must obliged entities report suspicious transactions to the FIU?**


**Attendu** `eu-amld-2015-849:art33:1` — CHAPTER IV - REPORTING OBLIGATIONS > SECTION 1 - General provisions > Article 33

> 1. Member States shall require obliged entities, and, where applicable, their directors and employees, to cooperate fully by promptly: (a) informing the FIU, including by filing a report, on their own initiative, where the obliged entity knows, suspects or has reasonable grounds to suspect that funds, regardless of the amount involved, are the proceeds of criminal activity or are related to terrorist financing, and by promptly responding to requests by the FIU for additional information in such cases; and (b) providing the FIU directly, at its request, with all necessary information. All suspicious transactions, including attempted transactions, shall be reported. 2. The person appointed in accordance with point (a) of Article 8(4) shall transmit the information referred to in paragraph 1 of this Article to the FIU of the Member State in whose territory the obliged entity transmitting the information is established.


**Attendu** `eu-amlr-2024-1624:art69:1` — CHAPTER V - REPORTING OBLIGATIONS > Article 69 - Reporting of suspicions

> 1. Obliged entities, and, where applicable, their directors and employees, shall cooperate fully with the FIU by promptly: (a) reporting to the FIU, on their own initiative, where the obliged entity knows, suspects or has reasonable grounds to suspect that funds or activities, regardless of the amount involved, are the proceeds of criminal activity or are related to terrorist financing or criminal activity and by responding to requests by the FIU for additional information in such cases; (b) providing the FIU, at its request, with all necessary information, including information on transaction records, within the deadlines imposed. All suspicious transactions, including attempted transactions and suspicions arising from the inability to conduct customer due diligence shall be reported in accordance with the first subparagraph. For the purposes of the first subparagraph, obliged entities shall reply to requests for information by the FIU within 5 working days. In justified and urgent cases, FIUs may shorten that deadline, including to less than 24 hours. By way of derogation from the third subparagraph, the FIU may extend the deadline for a response beyond the 5 working days where it considers it justified and provided that the extension does not undermine the FIU’s analysis. 2. For the purposes of paragraph 1, obliged entities shall assess transactions or activities carried out by their customers on the basis of and against any relevant fact and information known to them or which they are in possession of. Where necessary, obliged entities shall prioritise their assessment taking into consideration the urgency of the transaction or activity and the risks affecting the Member State in which they are established.


**Attendu** `eu-amlr-2024-1624:art69:2` — CHAPTER V - REPORTING OBLIGATIONS > Article 69 - Reporting of suspicions

> Where necessary, obliged entities shall prioritise their assessment taking into consideration the urgency of the transaction or activity and the risks affecting the Member State in which they are established. A suspicion pursuant to paragraph 1, point (a), shall be based on the characteristics of the customer and their counterparts, the size and nature of the transaction or activity or the methods and patterns thereof, the link between several transactions or activities, the origin, destination or use of funds, or any other circumstance known to the obliged entity, including the consistency of the transaction or activity with the information obtained pursuant to Chapter III including the risk profile of the client. 3. By 10 July 2026, AMLA shall develop draft implementing technical standards and submit them to the Commission for adoption. Those draft implementing technical standards shall specify the format to be used for the reporting of suspicions pursuant to paragraph 1, point (a), and for the provision of transaction records pursuant to paragraph 1, point (b). 4. Power is conferred on the Commission to adopt the implementing technical standards referred to in paragraph 3 of this Article in accordance with Article 53 of Regulation (EU) 2024/1620. 5. By 10 July 2027, AMLA shall issue guidelines on indicators of suspicious activity or behaviours. Those guidelines shall be periodically updated. 6. The compliance officer appointed in accordance with Article 11(2) shall transmit the information referred to in paragraph 1 of this Article to the FIU of the Member State in whose territory the obliged entity transmitting the information is established. 7.


**Attendu** `eu-amlr-2024-1624:art69:3` — CHAPTER V - REPORTING OBLIGATIONS > Article 69 - Reporting of suspicions

> Those guidelines shall be periodically updated. 6. The compliance officer appointed in accordance with Article 11(2) shall transmit the information referred to in paragraph 1 of this Article to the FIU of the Member State in whose territory the obliged entity transmitting the information is established. 7. Obliged entities shall ensure that the compliance officer appointed in accordance with Article 11(2), as well as any employee or person in a comparable position, including agents and distributors, involved in the performance of the tasks covered by this Article are protected against retaliation, discrimination and any other unfair treatment for carrying out those tasks. This paragraph shall not affect the protection that the persons referred to in the first subparagraph may be entitled to under Directive (EU) 2019/1937. 8. Where the activities of a partnership for information sharing result in the knowledge, suspicion or reasonable grounds to suspect that funds, regardless of the amount involved, are the proceeds of criminal activity or are related to terrorist financing, obliged entities which identified suspicions in relation to the activities of their customers may designate one among them which shall be tasked with the submission of a report to the FIU pursuant to paragraph 1, point (a). Such submission shall include at least the name and contact details of all the obliged entities that participated in the activities giving rise to the report. Where the obliged entities referred to in the first subparagraph are established in several Member States, the information shall be reported to each relevant FIU. To that end, obliged entities shall ensure that the report is submitted by an obliged entity within the territory of the Member States where the FIU is located.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `eu-amlr-2024-1624:rct138:1` — Recitals<br>(138) Transactions should be assessed on the basis of information known or which should be known to the obliged entity. That includes relevant information from agents, distributors and service providers. Where the underlying predicate offence is not known or apparent to the obliged entity, the role of identifying and reporting suspicious transactions is fulfilled more efficiently by focusing on de…


- `fatf-va-rba-2021:p89:2` — PART THREE: APPLICATION OF FATF STANDARDS TO COUNTRIES AND COMPETENT AUTHORITIES > STR reporting and tipping-off<br>300.Recommendation 20. VASPs and other obliged entities that engage in or provide VA activities, products, and services should have the ability to flag for further analysis any unusual or suspicious movements of funds or transactions—including those involving or relating to VAs—or activity that is otherwise indicative of potential involvement in illicit activity regardless of whether the transacti…


- `eu-amlr-2024-1624:rct136:1` — Recitals<br>(136) Suspicious transactions, including attempted transactions, and other information relevant to money laundering, its predicate offences and terrorist financing, should be reported to the FIU, which should serve as a single central national unit for receiving and analysing reported suspicions and for disseminating to the competent authorities the results of its analyses. All suspicious transact…


- `eu-amlr-2024-1624:rct149:1` — Recitals<br>(149) While partnerships for information sharing enable the exchange of operational information and personal data under strict safeguards, those exchanges should not replace the requirements under this Regulation to report any suspicion to the competent FIU. Therefore, when obliged entities identify suspicious activities on the basis of information obtained in the context of a partnership for info…


- `eu-amlr-2024-1624:rct140:1` — Recitals<br>(140) FIUs should be able to obtain swiftly from any obliged entity all the necessary information relating to their functions. Their unfettered and swift access to information is essential to ensure that flows of money can be properly traced and illicit networks and flows detected at an early stage. The need for FIUs to obtain additional information from obliged entities based on a suspicion of mo…


</details>


---

## q50 · eu_law · legal

**Are anonymous accounts and anonymity-enhancing coins allowed for crypto-asset service providers?**


**Attendu** `eu-amlr-2024-1624:art79:1` — CHAPTER VIII - MEASURES TO MITIGATE RISKS DERIVING FROM ANONYMOUS INSTRUMENTS > Article 79 - Anonymous accounts and bearer shares and bearer share warrants

> 1. Credit institutions, financial institutions and crypto-asset service providers shall be prohibited from keeping anonymous bank and payment accounts, anonymous passbooks, anonymous safe-deposit boxes or anonymous crypto-asset accounts as well as any account otherwise allowing for the anonymisation of the customer account holder or the anonymisation or increased obfuscation of transactions, including through anonymity-enhancing coins. Owners and beneficiaries of existing anonymous bank or payment accounts, anonymous passbooks, anonymous safe-deposit boxes held by credit institutions or financial institutions, or crypto-asset accounts shall be subject to customer due diligence measures before those accounts, passbooks, or deposit boxes are used in any way. 2. Credit institutions and financial institutions acting as acquirers within the meaning of Article 2, point (1), of Regulation (EU) 2015/751 of the European Parliament and of the Council shall not accept payments carried out with anonymous prepaid cards issued in third countries, unless otherwise provided for in the regulatory technical standards adopted by the Commission in accordance with Article 28 of this Regulation on the basis of a proven low risk. 3. Companies shall be prohibited from issuing bearer shares, and shall convert all existing bearer shares into registered shares, shall immobilise them within the meaning of Article 2(1), point (3), of Regulation (EU) No 909/2014, or deposit them with a financial institution by 10 July 2029.


**Attendu** `eu-amlr-2024-1624:rct160:1` — Recitals

> (160) The anonymity of crypto-assets exposes them to risks of misuse for criminal purposes. Anonymous crypto-asset accounts, as well as other anonymising instruments, do not allow the traceability of crypto-asset transfers, and make it difficult to identify linked transactions that might raise suspicion or to apply an adequate level of customer due diligence. In order to ensure effective application of AML/CFT requirements to crypto-assets, it is necessary to prohibit the provision and the custody of anonymous crypto-asset accounts or accounts allowing for the anonymisation or the increased obfuscation of transactions by crypto-asset service providers, including through anonymity-enhancing coins. That prohibition does not apply to providers of hardware and software or providers of self-hosted wallets insofar as they do not possess access to or control over those crypto-asset wallets.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `eu-amlr-2024-1624:art2:10` — CHAPTER I - GENERAL PROVISIONS > SECTION 1 - Subject matter and definitions > Article 2 - Definitions<br>(b) for crypto-asset service providers: an entity whose name appears in the register established by the European Securities and Markets Authority pursuant to Article 110 of Regulation (EU) 2023/1114 or third country entity providing crypto-asset services without being licensed or registered nor subject to AML/CFT supervision there; (24) ‘crypto-asset account’ means a crypto-asset account as define…


- `eu-tfr-2023-1113:rct44:1` — Recitals<br>(44) Given the potential threat of money laundering and terrorist financing presented by anonymous transfers, it is appropriate to require payment service providers to request information on the payer and the payee and to require crypto-asset service providers to request information on the originator and the beneficiary. In line with the risk-based approach developed by FATF, it is appropriate to …


- `eu-amld-2015-849:art10:1` — CHAPTER II - CUSTOMER DUE DILIGENCE > SECTION 1 - General provisions > Article 10<br>1. Member States shall prohibit their credit institutions and financial institutions from keeping anonymous accounts, anonymous passbooks or anonymous safe-deposit boxes. Member States shall, in any event, require that the owners and beneficiaries of existing anonymous accounts, anonymous passbooks or anonymous safe-deposit boxes be subject to customer due diligence measures no later than 10 Janua…


- `eu-tfr-2023-1113:rct45:1` — Recitals<br>(45) Crypto-asset service providers, like all obliged entities, should assess and monitor the risk related to their clients, products and delivery channels. Crypto-asset service providers should also assess the risk related to their transactions, including where performing transfers to or from self-hosted addresses. In the event that the crypto-asset service provider is or becomes aware that the i…


- `eu-tfr-2023-1113:rct59:1` — Recitals<br>(59) At present, Directive (EU) 2015/849 only applies to two categories of crypto-asset service providers, namely, custodial wallet providers and providers engaged in exchange services between virtual currencies and fiat currencies. In order to close existing loopholes in the anti-money laundering and counter-terrorist financing framework and to align Union law with international recommendations, …


</details>


---

## q51 · eu_law · legal

**What due diligence applies to cross-border correspondent relationships with crypto-asset service providers?**


**Attendu** `eu-amlr-2024-1624:art37:1` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 4 - Enhanced due diligence > Article 37 - Specific enhanced due diligence measures for cross-border correspondent relationships for crypto-asset service providers

> 1. By way of derogation from Article 36, with respect to cross-border correspondent relationships involving the execution of crypto-asset services, with a respondent entity not established in the Union and providing similar services, including transfers of crypto-assets, crypto-asset service providers shall, in addition to the customer due diligence measures laid down in Article 20, when entering into a business relationship, be required to: (a) determine if the respondent entity is licensed or registered; (b) gather sufficient information about the respondent entity to understand fully the nature of the respondent’s business and to determine from publicly available information the reputation of the entity and the quality of supervision; (c) assess the respondent entity’s AML/CFT controls; (d) obtain approval from senior management before establishing the new correspondent relationship; (e) document the respective responsibilities of each party to the correspondent relationship; (f) with respect to payable-through crypto-asset accounts, be satisfied that the respondent entity has verified the identity of, and performed ongoing due diligence on, the customers having direct access to accounts of the correspondent entity, and that it is able to provide relevant customer due diligence data to the correspondent entity, upon request. Where crypto-asset service providers decide to terminate correspondent relationships for reasons relating to AML/CFT policy, they shall document their decision. Crypto-asset service providers shall update the due diligence information for the correspondent relationship on a regular basis or when new risks emerge in relation to the respondent entity. 2.


**Attendu** `eu-amlr-2024-1624:art37:2` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 4 - Enhanced due diligence > Article 37 - Specific enhanced due diligence measures for cross-border correspondent relationships for crypto-asset service providers

> Crypto-asset service providers shall update the due diligence information for the correspondent relationship on a regular basis or when new risks emerge in relation to the respondent entity. 2. Crypto-asset service providers shall take into account the information collected pursuant to paragraph 1 in order to determine, on a risk sensitive basis, the appropriate measures to be taken to mitigate the risks associated with the respondent entity. 3. By 10 July 2027, AMLA shall issue guidelines to specify the criteria and elements that crypto-asset service providers shall take into account for conducting the assessment referred to in paragraph 1 and the risk mitigating measures referred to in paragraph 2, including the minimum action to be taken by crypto-asset service providers upon identification that the respondent entity is not registered or licensed.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `eu-tfr-2023-1113:rct60:1` — Recitals<br>(60) Relationships established between crypto-asset service providers and entities established in third countries for the purpose of executing transfers of crypto-assets or the provision of similar crypto-asset services present similarities to correspondent banking relationships established with a third country’s respondent institution. As those relationships are characterised by an ongoing and re…


- `eu-amld-2015-849:art19b:1` — CHAPTER II - CUSTOMER DUE DILIGENCE > SECTION 3 - Enhanced customer due diligence > Article 19b<br>1. By way of derogation from Article 19, with respect to cross-border correspondent relationships involving the execution of crypto-asset services as defined in Article 3(1), point (16), of Regulation (EU) 2023/1114, with the exception of point (h) of that point, with a respondent entity not established in the Union and providing similar services, including transfers of crypto-assets, Member State…


- `eu-amlr-2024-1624:rct80:1` — Recitals<br>(80) Cross-border correspondent relationships with a third country’s respondent institution are characterised by their on-going, repetitive nature. Moreover, not all cross-border correspondent banking services present the same level of money laundering and terrorist financing risks. Therefore, the intensity of the enhanced due diligence measures should be determined by application of the principle…


- `eu-amld-2015-849:art19b:2` — CHAPTER II - CUSTOMER DUE DILIGENCE > SECTION 3 - Enhanced customer due diligence > Article 19b<br>Where crypto-asset service providers decide to terminate correspondent relationships for reasons relating to anti-money laundering and counter-terrorist financing policy, they shall document and record their decision. Crypto-asset service providers shall update the due diligence information for the correspondent relationship on a regular basis or when new risks emerge in relation to the respondent…


- `eu-amlr-2024-1624:art36:1` — CHAPTER III - CUSTOMER DUE DILIGENCE > SECTION 4 - Enhanced due diligence > Article 36 - Specific enhanced due diligence measures for cross-border correspondent relationships<br>With respect to cross-border correspondent relationships, including relationships established for securities transactions or fund transfers, involving the execution of payments with a third-country respondent institution, in addition to the customer due diligence measures laid down in Article 20, credit institutions and financial institutions shall, when entering into a business relationship, be r…


</details>


---

## q52 · eu_law · legal

**What is the limit on large cash payments for goods or services?**


**Attendu** `eu-amlr-2024-1624:art80:1` — CHAPTER VIII - MEASURES TO MITIGATE RISKS DERIVING FROM ANONYMOUS INSTRUMENTS > Article 80 - Limits to large cash payments in exchange for goods or services

> 1. Persons trading in goods or providing services may accept or make a payment in cash only up to an amount of EUR 10 000 or the equivalent in national or foreign currency, whether the transaction is carried out in a single operation or in several operations which appear to be linked. 2. Member States may adopt lower limits following consultation of the European Central Bank in accordance with Article 2(1) of Council Decision 98/415/EC. Those lower limits shall be notified to the Commission within 3 months of the measure being introduced at national level. 3. When limits already exist at national level which are below the limit set out in paragraph 1, they shall continue to apply. Member States shall notify those limits to the Commission by 10 October 2024. 4. The limit referred to in paragraph 1 shall not apply to: (a) payments between natural persons who are not acting in a professional capacity; (b) payments or deposits made at the premises of credit institutions, electronic money issuers as defined in Article 2, point (3), of Directive 2009/110/EC and payment service providers as defined in Article 4, point (11), of Directive (EU) 2015/2366. Payments or deposits referred to in the first subparagraph, point (b) above the limit shall be reported to the FIU within the deadlines imposed by the FIU. 5. Member States shall ensure that appropriate measures, including the imposition of penalties, are taken against natural or legal persons acting in their professional capacity which are suspected of a breach of the limit set out in paragraph 1, or of a lower limit adopted by the Member States. 6.


**Attendu** `eu-amlr-2024-1624:rct61:1` — Recitals

> (61) The introduction of a Union-wide limit to large cash payments mitigates the risks associated with the use of such payments. However, obliged entities that carry out transactions in cash below that limit remain vulnerable to risks of money laundering and terrorist financing as they provide a point of entry into the Union’s financial system. Therefore, it is necessary to require the application of customer due diligence measures to mitigate the risks of misuse of cash. To ensure that the measures are proportionate with the risks posed by transactions of a value lower than EUR 10 000, such measures should be limited to the identification and verification of the customer and the beneficial owner when carrying out occasional transactions in cash of at least EUR 3 000. That limitation does not relieve the obliged entity from applying all customer due diligence measures whenever there is a suspicion of money laundering or terrorist financing, or from reporting suspicious transactions to the FIU.


<details><summary>Autres passages bien classés (non étiquetés)</summary>


- `eu-amlr-2024-1624:rct161:1` — Recitals<br>(161) The use of large cash payments is highly vulnerable to money laundering and terrorist financing, and that vulnerability has not been sufficiently mitigated by the requirement for persons trading in goods to be subject to anti-money laundering rules when making or receiving cash payments of EUR 10 000 or more. At the same time, differences in approaches among Member States have undermined the…


- `eu-amlr-2024-1624:rct18:1` — Recitals<br>(18) Directive (EU) 2015/849 set out to mitigate the money laundering and terrorist financing risks posed by large cash payments by including persons trading in goods among obliged entities where they make or receive payments in cash above EUR 10 000, whilst allowing Member States to introduce stricter measures. Such an approach has shown to be ineffective in light of the poor understanding and ap…


- `eu-amlr-2024-1624:rct164:1` — Recitals<br>(164) The Commission should assess the costs, benefits and impacts of adjusting the limit for large cash payments at Union level with a view to levelling further the playing field for businesses and reducing opportunities for criminals to use cash for money laundering. That assessment should consider in particular the most appropriate level for a harmonised limit to cash payments at Union level co…


- `eu-amlr-2024-1624:rct163:1` — Recitals<br>(163) There might be cases where reasons of force majeure, such as those caused by natural catastrophes, result in a widespread loss of access to payment mechanisms other than cash. In such cases, Member States should be able to suspend the application of the limit on large cash payments. Such a suspension is an extraordinary measure and should only be applied where necessary as a response to exce…


- `eu-amlr-2024-1624:art80:2` — CHAPTER VIII - MEASURES TO MITIGATE RISKS DERIVING FROM ANONYMOUS INSTRUMENTS > Article 80 - Limits to large cash payments in exchange for goods or services<br>5. Member States shall ensure that appropriate measures, including the imposition of penalties, are taken against natural or legal persons acting in their professional capacity which are suspected of a breach of the limit set out in paragraph 1, or of a lower limit adopted by the Member States. 6. The overall level of the penalties shall be calculated, in accordance with the relevant provisions of…


</details>


---

## u01 · out_of_scope · behaviour

**The transaction is one hop of a peeling chain: each hop sends a small output and returns the change to a fresh address.**


_Note : No passage in the corpus answers this question (checked by keyword search)._


Question **sans réponse attendue** (sert à tester le refus). Vérifie qu'aucun passage ci-dessous n'y répond.


---

## u02 · out_of_scope · analyst

**What were the average Bitcoin transaction fees in 2019?**


_Note : No passage in the corpus answers this question (checked by keyword search)._


Question **sans réponse attendue** (sert à tester le refus). Vérifie qu'aucun passage ci-dessous n'y répond.


---

## u03 · out_of_scope · analyst

**Which LightGBM hyperparameters work best for fraud detection?**


_Note : No passage in the corpus answers this question (checked by keyword search)._


Question **sans réponse attendue** (sert à tester le refus). Vérifie qu'aucun passage ci-dessous n'y répond.


---

## u04 · out_of_scope · behaviour

**A CoinJoin transaction merges inputs from many unrelated users into a single transaction.**


_Note : No passage in the corpus answers this question (checked by keyword search)._


Question **sans réponse attendue** (sert à tester le refus). Vérifie qu'aucun passage ci-dessous n'y répond.


---

## u05 · out_of_scope · analyst

**What is the reporting threshold of the US Currency Transaction Report under the Bank Secrecy Act?**


_Note : No passage in the corpus answers this question (checked by keyword search)._


Question **sans réponse attendue** (sert à tester le refus). Vérifie qu'aucun passage ci-dessous n'y répond.
