# Bounded training-neighbour reading pack

Only listed query/control/top2 neighbour full texts; labels are development-only. Neighbours may recur across queries.

## ID 37 | Label 4 | iclp/2025
Decompiling Language Models into Logic Programs.
Own held-out active rank 44/284 in outer-0 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/21ab1f4452fa0e306fb9ddc37ce48f061cbd864f; authors: 
Source: https://ceur-ws.org/Vol-4117/PEG-Regular-6.pdf; flags: ; version: not_established_by_this_metadata_audit
In this paper, we sketch a strategy to take advantage of LLM’s capabilities with natural language processing while avoiding the risk of incorrect outputs. We aim to extract knowledge from LLMs into logic programs and queries and, therefore, add LLMs to the materials and tools used to teach logic programming.

## ID 43 | Label 5 | iclp/2025
A Legal Logic Programming Framework for Autonomous Vehicles.
Own held-out active rank 101/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/89283796e7011f1e43d87fcf9868c7392c36a79f; authors: VINEEL TUMMALA, DANIELA INCLEZAN
Source: https://ceur-ws.org/Vol-4117/LPLR2025_paper_2.pdf; flags: ; version: not_established_by_this_metadata_audit
In this paper, we present a framework for representing and reasoning with traffic rules in Autonomous Vehicles (AVs). We base the work on a fragment of the United Kingdom’s Highway Code (HC), which outlines legal requirements and good practices to fulfil reasonable duty of care. Humans and AVs will have to interact on shared roads, so we propose that a unitary, high-level computational model to be used by both types of users, which would represent shared knowledge and practice of road use, road users, and legal rules such as they appear in the HC. The road use of AVs should be consistent with the expectations of human actors. We abstract from the specifics of data acquisition, actuator use, and vehicle control to focus on reasoning with the state of the world visible to the vehicle, it’s intended action, and the reason (i.e., justification) for that action. To provide such a model, we represent portions of the HC in Logical English (LE), a controlled natural language that translates into Prolog, that is then used by the vehicle; it also provides a human readable interface. The system is composed of multiple agents that have different goals: the vehicle, violation detectors, and a validator that evaluates the violations, taking into consideration mitigating factors. These systems cooperate to obtain an environment where vehicles can reason with rules in a complex, defeasible way, while maintaining safety and responsibility when determining the validity of an action.

## ID 83 | Label 2 | iclp/2025
Correcting Autonomous Driving Object Detection Misclassifications with Automated Commonsense Reasoning.
Own held-out active rank 64/284 in outer-0 (not a training prediction in a query's fold).
Original identifier: 10.4204/eptcs.439.10; authors: Keegan Kimbrell, Wang Tianhao, Feng Chen, Gopal Gupta
Source: https://openalex.org/W7119988318; flags: corpus_verified_dehyphenation; version: not_established_by_this_metadata_audit
Autonomous Vehicle (AV) technology has been heavily researched and sought after, yet there are no SAE Level 5 AVs available today in the marketplace. We contend that over-reliance on machine learning technology is the main reason. Use of automated commonsense reasoning technology, we believe, can help achieve SAE Level 5 autonomy. In this paper, we show how automated commonsense reasoning technology can be deployed in situations where there are not enough data samples available to train a deep learning-based AV model that can handle certain abnormal road scenarios. Specifically, we consider two situations where (i) a traffic signal is malfunctioning at an intersection and (ii) all the cars ahead are slowing down and steering away due to an unexpected obstruction (e.g., animals on the road). We show that in such situations, our commonsense reasoning-based solution accurately detects traffic light colors and obstacles not correctly captured by the AV's perception model. We also provide a pathway for efficiently invoking commonsense reasoning by measuring uncertainty in the computer vision model and using commonsense reasoning to handle uncertain scenarios. We describe our experiments conducted using the CARLA simulator and the results obtained. The main contribution of our research is to show that automated commonsense reasoning effectively corrects AV-based object detection misclassifications and that hybrid models provide an effective pathway to improving AV perception.

## ID 91 | Label 4 | iclp/2024
Computational Thinking with Logic Programming.
Own held-out active rank 21/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/7e0fead18cbcd3a48aab391ef133a161aa0a267b; authors: 
Source: https://ceur-ws.org/Vol-3799/paper8PEG2.0.pdf; flags: ; version: not_established_by_this_metadata_audit
Computational thinking is a problem-solving approach that involves breaking down complex problems into smaller, manageable parts, recognizing patterns, abstracting general principles, and devising algorithms to solve them. It can be thought of as an algorithmic method of thinking. Our thesis is that to learn to think computationally, one must first learn to think logically. In this work-in-progress paper we explore how logic programming, answer set programming (ASP) in particular, can aid in learning to think logically. We discuss how ASP can be used to help students organize their thoughts as well as make them understand various processes involved in human thinking. We believe that this will facilitate the teaching of computational thinking to students.

## ID 107 | Label 4 | iclp/2024
Controlled Natural Language Models.
Own held-out active rank 28/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/87145d100bdb1aa8ed2e0c093c04d02007aa5685; authors: Francis Frydman
Source: https://ceur-ws.org/Vol-3799/paper10PEG2.0.pdf; flags: ; version: not_established_by_this_metadata_audit
A controlled natural language (CNL) is a simplified version of a natural language designed to be more precise and unambiguous. Only specific terms are allowed, reducing lexical ambiguity. The arrangement of words is strictly defined to ensure clarity. A model is normally developed to represent those particular aspects of a language and to embody a controlled form of the language for specific purposes. Language models come in many forms. In this paper, we use formulas, organized as logic programs, to describe relationships between objects. Large Language Models (LLMs) are also models. They fit into the category of mathematical models. Before the advent of deep learning and LLMs, language modeling was primarily based on statistical methods. Grammars can be considered models of languages, too. Combining the strengths of grammar and LLMs can significantly enhance language generation and understanding. The literature review was conducted with the assistance of the Gemini language model, which helped identify key studies and relevant information.

## ID 125 | Label 3 | iclp/2024
LP-LM: No Hallucinations in Question Answering with Logic Programming.
Own held-out active rank 12/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: 10.4204/eptcs.416.5; authors: Katherine Wu, Yanhong A. Liu
Source: https://openalex.org/W4407349603; flags: ; version: not_established_by_this_metadata_audit
Large language models (LLMs) are able to generate human-like responses to user queries. However, LLMs exhibit inherent limitations, especially because they hallucinate. This paper introduces LP-LM, a system that grounds answers to questions in known facts contained in a knowledge base (KB), facilitated through semantic parsing in Prolog, and always produces answers that are reliable. LP-LM generates a most probable constituency parse tree along with a corresponding Prolog term for an input question via Prolog definite clause grammar (DCG) parsing. The term is then executed against a KB of natural language sentences also represented as Prolog terms for question answering. By leveraging DCG and tabling, LP-LM runs in linear time in the size of input sentences for sufficiently many grammar rules. Performing experiments comparing LP-LM with current well-known LLMs in accuracy, we show that LLMs hallucinate on even simple questions, unlike LP-LM.

## ID 144 | Label 1 | iclp/2024
Commonsense Reasoning-Aided Autonomous Vehicle Systems.
Own held-out active rank 88/284 in outer-0 (not a training prediction in a query's fold).
Original identifier: 10.4204/eptcs.416.36; authors: Keegan Kimbrell
Source: https://openalex.org/W4407349709; flags: ; version: not_established_by_this_metadata_audit
Autonomous Vehicle (AV) systems have been developed with a strong reliance on machine learning techniques. While machine learning approaches, such as deep learning, are extremely effective at tasks that involve observation and classification, they struggle when it comes to performing higher level reasoning about situations on the road. This research involves incorporating commonsense reasoning models that use image data to improve AV systems. This will allow AV systems to perform more accurate reasoning while also making them more adjustable, explainable, and ethical. This paper will discuss the findings so far and motivate its direction going forward.

## ID 158 | Label 1 | iclp/2023
Geometric reasoning on the Traveling Salesperson Problem: comparing Answer Set Programming and Constraint Logic Programming Approaches.
Own held-out active rank 21/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/4173ce0062c46ab7cee6fa30aee5edbdf5f2e4da; authors: Alessandro Bertagnon, Marco Gavanelli
Source: https://ceur-ws.org/Vol-3437/paper1ASPOCP.pdf; flags: ; version: not_established_by_this_metadata_audit
The Traveling Salesperson Problem ( TSP) is one of the best-known problems in computer science. Many instances and real world applications fall into the Euclidean TSP special case, in which each node is identified by its coordinates on the plane and the Euclidean distance is used as cost function. It is worth noting that in the Euclidean TSP more information is available than in the general case; in a previous publication, the use of geometric information has been exploited to speedup TSP solving for Constraint Logic Programming (CLP) solvers. In this work, we study the applicability of geometric reasoning to the Euclidean TSP in the context of an ASP computation. We compare experimentally a classical ASP approach to the TSP and the effect of the reasoning based on geometric properties. We also compare the speedup of the additional filtering based on geometric information on an Answer Set Programming ( ASP) solver and a CLP on Finite Domain (CLP(FD)) solver.

## ID 165 | Label 2 | iclp/2023
Legal Compliance Checking of Autonomous Driving with Formalized Traffic Rule Exceptions.
Own held-out active rank 150/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/c2b4eda0e084a3be9af5c6426d7f908fa6acb83b; authors: xi zheng
Source: https://ceur-ws.org/Vol-3437/paper4LPLR.pdf; flags: ; version: not_established_by_this_metadata_audit
Autonomous driving (AD) systems need to obey traffic rules and sometimes execute critical maneuvers that breach existing rules to ensure safe and rule-compliant driving. To endow such legal knowledge to the AD module, we need to formalize rules considering expressiveness, decidability, scalability, and adaptability. This paper critically examines possible formalization methods and demonstrates how we can model traffic rule exceptions for compliance checking of AD models. This ensures that AD systems are safe and can identify situations requiring more complex reasoning, such as exempting ongoing rule processes. We formalize legal traffic rule exceptions hierarchically and modularly in temporal logic and ground them to sensor data for assessing model compliance. Moreover, we introduce a parsed tree structure that supports and aids neural network-based models with formal rules. We evaluate our approach by monitoring vehicle trajectories against formalized traffic rules and handling rule exceptions in various traffic scenarios. Our results show that our approach can effectively represent complex traffic rules and monitor the safety and efficiency of AD systems against legal specifications. This paper contributes to the field of legal reasoning and compliance checking by providing a methodology for formalizing traffic rules from a rule-exception perspective in a machine-readable form based on sensor data limitations.

## ID 170 | Label 5 | iclp/2023
Beyond Logic Programming for Legal Reasoning.
Own held-out active rank 31/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/e7246ed54035a7e041ab8932d89d537610f5ad76; authors: Francesca Toni
Source: http://arxiv.org/abs/2306.16632v1; flags: ; version: v1
Logic programming has long being advocated for legal reasoning, and several approaches have been put forward relying upon explicit representation of the law in logic programming terms. In this position paper we focus on the PROLEG logic-programming-based framework for formalizing and reasoning with Japanese presupposed ultimate fact theory. Specifically, we examine challenges and opportunities in leveraging deep learning techniques for improving legal reasoning using PROLEG identifying four distinct options ranging from enhancing fact extraction using deep learning to end-to-end solutions for reasoning with textual legal descriptions. We assess advantages and limitations of each option, considering their technical feasibility, interpretability, and alignment with the needs of legal practitioners and decision-makers. We believe that our analysis can serve as a guideline for developers aiming to build effective decision-support systems for the legal domain, while fostering a deeper understanding of challenges and potential advancements by neuro-symbolic approaches in legal applications.

## ID 174 | Label 1 | iclp/2023
Argument analysis using Answer Set Programming and Semantics-guided Large Language Models.
Own held-out active rank 13/284 in outer-0 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/ba37e76e2493b6f85c1add40c80132a87f653740; authors: Fabrizio Riguzzi
Source: https://ceur-ws.org/Vol-3437/paper6GDE.pdf; flags: ; version: not_established_by_this_metadata_audit
Argumentation is used to make important decisions based on the information available. We tackle the question of whether it is possible to automatically extract argumentation from a given set of documents to justify a given claim. We propose a framework that (i) extracts an argumentation structure from a given set of documents using Large Language Models (LLMs), (ii) represents it as an answer set program, (iii) and then uses the answer set program to prove the claim. We use a semantics-guided approach that leverages the FrameNet lexical database to generate sub-claims that are anchored to the concepts related to the claim. We demonstrate the efficacy of our method with an example.

## ID 178 | Label 5 | iclp/2023
Reliable Natural Language Understanding with Large Language Models and Answer Set Programming.
Own held-out active rank 4/284 in outer-1 (not a training prediction in a query's fold).
Original identifier: 10.4204/eptcs.385.27; authors: Abhiramon Rajasekharan, Yankai Zeng, Parth Padalkar, Gopal Gupta
Source: https://openalex.org/W4386211255; flags: ; version: not_established_by_this_metadata_audit
Humans understand language by extracting information (meaning) from sentences, combining it with existing commonsense knowledge, and then performing reasoning to draw conclusions.While large language models (LLMs) such as GPT-3 and ChatGPT are able to leverage patterns in the text to solve a variety of NLP tasks, they fall short in problems that require reasoning.They also cannot reliably explain the answers generated for a given question.In order to emulate humans better, we propose STAR, a framework that combines LLMs with Answer Set Programming (ASP).We show how LLMs can be used to effectively extract knowledge-represented as predicates-from language.Goal-directed ASP is then employed to reliably reason over this knowledge.We apply the STAR framework to three different NLU tasks requiring reasoning: qualitative reasoning, mathematical reasoning, and goal-directed conversation.Our experiments reveal that STAR is able to bridge the gap of reasoning in NLU tasks, leading to significant performance improvements, especially for smaller LLMs, i.e., LLMs with a smaller number of parameters.NLU applications developed using the STAR framework are also explainable: along with the predicates generated, a justification in the form of a proof tree can be produced for a given output.

## ID 183 | Label 3 | iclp/2023
Deontic Paradoxes in ASP with Weak Constraints.
Own held-out active rank 141/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: 10.4204/eptcs.385.39; authors: Christian Hatschka, Agata Ciabattoni, Thomas Eiter
Source: https://openalex.org/W4386211076; flags: ; version: not_established_by_this_metadata_audit
The rise of powerful AI technology for a range of applications that are sensitive to legal, social, and ethical norms demands decision-making support in presence of norms and regulations.Normative reasoning is the realm of deontic logics, that are challenged by well-known benchmark problems (deontic paradoxes), and lack efficient computational tools.In this paper, we use Answer Set Programming (ASP) for addressing these shortcomings and showcase how to encode and resolve several well-known deontic paradoxes utilizing weak constraints.By abstracting and generalizing this encoding, we present a methodology for translating normative systems in ASP with weak constraints.This methodology is applied to "ethical" versions of Pac-man, where we obtain a comparable performance with related works, but ethically preferable results.

## ID 186 | Label 5 | iclp/2023
Explanations for Answer Set Programming.
Own held-out active rank 1/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/371c34651098bd4cf7a0d3a19ec27824bb4a64a0; authors: 
Source: http://arxiv.org/abs/2308.15879v1; flags: ; version: v1
The paper presents an enhancement of xASP, a system that generates explanation graphs for Answer Set Programming (ASP). Different from xASP, the new system, xASP2, supports different clingo constructs like the choice rules, the constraints, and the aggregates such as #sum, #min. This work formalizes and presents an explainable artificial intelligence system for a broad fragment of ASP, capable of shrinking as much as possible the set of assumptions and presenting explanations in terms of directed acyclic graphs.

## ID 206 | Label 1 | iclp/2023
Explainable and Trustworthy Traffic Sign Detection for Safe Autonomous Driving: An Inductive Logic Programming Approach.
Own held-out active rank 14/284 in outer-1 (not a training prediction in a query's fold).
Original identifier: 10.4204/eptcs.385.21; authors: Zahra Chaghazardi, Saber Fallah, Alireza Tamaddoni-Nezhad
Source: https://openalex.org/W4386211095; flags: ; version: not_established_by_this_metadata_audit
Traffic sign detection is a critical task in the operation of Autonomous Vehicles (AV), as it ensures the safety of all road users.Current DNN-based sign classification systems rely on pixel-level features to detect traffic signs and can be susceptible to adversarial attacks.These attacks involve small, imperceptible changes to a sign that can cause traditional classifiers to misidentify the sign.We propose an Inductive Logic Programming (ILP) based approach for stop sign detection in AVs to address this issue.This method utilises high-level features of a sign, such as its shape, colour, and text, to detect categories of traffic signs.This approach is more robust against adversarial attacks, as it mimics human-like perception and is less susceptible to the limitations of current DNN classifiers.We consider two adversarial attacking methods to evaluate our approach: Robust Physical Perturbation (PR2) and Adversarial Camouflage (AdvCam).These attacks are able to deceive DNN classifiers, causing them to misidentify stop signs as other signs with high confidence.The results show that the proposed ILP-based technique is able to correctly identify all targeted stop signs, even in the presence of PR2 and ADvCam attacks.The proposed learning method is also efficient as it requires minimal training data.Moreover, it is fully explainable, making it possible to debug AVs.

## ID 222 | Label 5 | iclp/2022
Translating Definitions into the Language of Logic Programming: A Case Study.
Own held-out active rank 47/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/b964f29f4fb6c2dd7419b26e9e632189eda0ac4c; authors: Christopher John Hogger
Source: https://ceur-ws.org/Vol-3193/short1ASPOCP.pdf; flags: ; version: not_established_by_this_metadata_audit
In the process of creating a declarative program, the programmer transforms a problem specification expressed in a natural language into an executable specification. We study the case when the given specification is expressed by a mathematically precise definition, and the goal is to write a program for an answer set solver.

## ID 233 | Label 4 | iclp/2022
A Causal Perspective on AI Deception in Games.
Own held-out active rank 119/284 in outer-1 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/8e80f9ae75a6915324a0aff53cd377ad60190ad0; authors: 
Source: https://ceur-ws.org/Vol-3193/paper2CAUSAL.pdf; flags: ; version: not_established_by_this_metadata_audit
Deception is a core challenge for AI safety and we focus on the problem that AI agents might learn deceptive strategies in pursuit of their objectives. We define the incentives one agent has to signal to and deceive another agent. We present several examples of deceptive artificial agents and show that our definition has desirable properties.

## ID 287 | Label 4 | iclp/2021
Weighted Conditional EL⊥ Knowledge Bases with Integer Weights: an ASP Approach.
Own held-out active rank 91/284 in outer-0 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/3e1e4834293c2a54be431109f7a7352de4777b6f; authors: Laura Giordano, Daniele Theseider Dupré
Source: https://arxiv.org/abs/2109.08286v1; flags: canonical_title_equivalence; version: v1
Weighted knowledge bases for description logics with typicality have been recently considered under a "concept-wise" multipreference semantics (in both the two-valued and fuzzy case), as the basis of a logical semantics of Multilayer Perceptrons. In this paper we consider weighted conditional EL^bot knowledge bases in the two-valued case, and exploit ASP and asprin for encoding concept-wise multipreference entailment for weighted KBs with integer weights.

## ID 312 | Label 3 | iclp/2020
Determining Action Reversibility in STRIPS Using Answer Set Programming.
Own held-out active rank 65/284 in outer-1 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/f01ad535f70351a8a1c59e7757a802eba2bb5e5c; authors: WOLFGANG FABER, MICHAEL MORAK, LUKÁŠ CHRPA
Source: https://ceur-ws.org/Vol-2678/paper2.pdf; flags: corpus_verified_dehyphenation;unicode_or_entity_repair; version: not_established_by_this_metadata_audit
In planning and reasoning about action and change, reversibility of actions is the problem of deciding whether the effects of an action can be reverted by applying other actions in order to return to the original state. While this problem has been studied for some time, recently there has been renewed interest in the context of the language PDDL. After reviewing the concepts, in this paper we propose a solution by leveraging an existing translation from PDDL domains and problems to Answer Set Programming (ASP). This work serves as the basis for the first sound and complete system for determining reversibility of PDDL actions, for now restricted to the STRIPS fragment.

## ID 328 | Label 5 | iclp/2020
A System for Explainable Answer Set Programming.
Own held-out active rank 1/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: 10.4204/eptcs.325.19; authors: Pedro Cabalar, Jorge Fandinno, Brais Muñiz
Source: https://openalex.org/W3088333893; flags: ; version: not_established_by_this_metadata_audit
We present xclingo, a tool for generating explanations from ASP programs annotated with text and labels. These annotations allow tracing the application of rules or the atoms derived by them. The input of xclingo is a markup language written as ASP comment lines, so the programs annotated in this way can still be accepted by a standard ASP solver. xclingo translates the annotations into additional predicates and rules and uses the ASP solver clingo to obtain the extension of those auxiliary predicates. This information is used afterwards to construct derivation trees containing textual explanations. The language allows selecting which atoms to explain and, in its turn, which atoms or rules to include in those explanations. We illustrate the basic features through a diagnosis problem from the literature.

## ID 344 | Label 1 | iclp/2020
Logic Programming and Machine Ethics.
Own held-out active rank 11/284 in outer-1 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/92c1111a2a9c4e8466db05e75a98827c763b9b2b; authors: Luís Moniz Pereira, Ari Saptawijaya
Source: http://arxiv.org/abs/2009.11186v1; flags: authors_disagree_review; version: v1
Transparency is a key requirement for ethical machines. Verified ethical behavior is not enough to establish justified trust in autonomous intelligent agents: it needs to be supported by the ability to explain decisions. Logic Programming (LP) has a great potential for developing such perspective ethical systems, as in fact logic rules are easily comprehensible by humans. Furthermore, LP is able to model causality, which is crucial for ethical decision making.

## ID 367 | Label 1 | iclp/2019
A Rule-Based System for Explainable Donor-Patient Matching in Liver Transplantation.
Own held-out active rank 32/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: 10.4204/eptcs.306.31; authors: Felicidad Aguado, Pedro Cabalar, Jorge Fandinno, Brais Muñiz, Gilberto Pérez, Francisco Suárez
Source: https://openalex.org/W2973953699; flags: ; version: not_established_by_this_metadata_audit
In this paper we present web-liver, a rule-based system for decision support in the medical domain, focusing on its application in a liver transplantation unit for implementing policies for donor-patient matching. The rule-based system is built on top of an interpreter for logic programs with partial functions, called lppf, that extends the paradigm of Answer Set Programming (ASP) adding two main features: (1) the inclusion of partial functions and (2) the computation of causal explanations for the obtained solutions. The final goal of web-liver is assisting the medical experts in the design of new donor-patient matching policies that take into account not only the patient severity but also the transplantation utility. As an example, we illustrate the tool behaviour with a set of rules that implement the utility index called SOFT.

## ID 381 | Label 1 | iclp/2019
Strong Equivalence for LPMLN Programs.
Own held-out active rank 251/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: 10.4204/eptcs.306.24; authors: Joohyung Lee, Man Luo
Source: https://openalex.org/W2945632386; flags: ; version: not_established_by_this_metadata_audit
LPMLN is a probabilistic extension of answer set programs with the weight scheme adapted from Markov Logic. We study the concept of strong equivalence in LPMLN, which is a useful mathematical tool for simplifying a part of an LPMLN program without looking at the rest of it. We show that the verification of strong equivalence in LPMLN can be reduced to equivalence checking in classical logic via a reduct and choice rules as well as to equivalence checking under the "soft" logic of here-and-there. The result allows us to leverage an answer set solver for LPMLN strong equivalence checking. The study also suggests us a few reformulations of the LPMLN semantics using choice rules, the logic of here-and-there, and classical logic.

## ID 452 | Label 5 | iclp/2016
The Functional Perspective on Advanced Logic Programming.
Own held-out active rank 55/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/2cbf027696e886568a5ea70796a48d3032b2e5b3; authors: Masato Takeichi, Tetsuo Ida
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 462 | Label 3 | kr/2025
A Logic-Based Framework for Database Repairs.
Own held-out active rank 120/284 in outer-0 (not a training prediction in a query's fold).
Original identifier: 10.24963/kr.2025/32; authors: Nicolas Fröhlich, Arne Meier, Nina Pardal, Jonni Virtema
Source: https://doi.org/10.24963/kr.2025/32; flags: ; version: not_established_by_this_metadata_audit
We introduce a general abstract framework for database repairs, where the repair notions are defined using formal logic. We distinguish between integrity constraints and so-called query constraints. The former are used to model consistency and desirable properties of the data (such as functional dependencies and independencies), while the latter relate two database instances according to their answers to the query constraints. The framework allows for a distinction between hard and soft queries, allowing the answers to a core set of queries to be preserved, as well as defining a distance between instances based on query answers. We illustrate how different repair notions from the literature can be modelled in our framework. The framework generalises both set-based and cardinality based repairs to semiring annotated databases. Finally, we initiate a complexity-theoretic analysis of consistent query answering and checking existence of a repair in our setting.

## ID 481 | Label 3 | kr/2025
A Reduct-based Approach to Skeptical Preferred Reasoning in Abstract Argumentation.
Own held-out active rank 117/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: 10.24963/kr.2025/13; authors: Lars Bengel, Julian Sander, Matthias Thimm
Source: https://doi.org/10.24963/kr.2025/13; flags: ; version: not_established_by_this_metadata_audit
We consider abstract argumentation frameworks and, in particular, the problem of skeptical reasoning wrt. preferred semantics, i.e., deciding whether a given argument is contained in every preferred extension of the argumentation framework. We introduce a novel SAT-based approach, building on recent results from the literature, that searches through complete extensions to efficiently decide this problem. It also employs effective simplification procedures to shorten computation times. As our experimental evaluation shows, our algorithm significantly outperforms state-of-the-art approaches.

## ID 485 | Label 3 | kr/2025
A Rule-Based Approach to Specifying Preferences over Conflicting Facts and Querying Inconsistent Knowledge Bases.
Own held-out active rank 92/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: 10.24963/kr.2025/17; authors: Meghyn Bienvenu, Camille Bourgaux, Katsumi Inoue, Robin Jean
Source: https://doi.org/10.24963/kr.2025/17; flags: ; version: not_established_by_this_metadata_audit
Repair-based semantics have been extensively studied as a means of obtaining meaningful answers to queries posed over inconsistent knowledge bases (KBs). While several works have considered how to exploit a priority relation between facts to select optimal repairs, the question of how to specify such preferences remains largely unaddressed. This motivates us to introduce a declarative rule-based framework for specifying and computing a priority relation between conflicting facts. As the expressed preferences may contain undesirable cycles, we consider the problem of determining when a set of preference rules always yields an acyclic relation, and we also explore a pragmatic approach that extracts an acyclic relation by applying various cycle removal techniques. Towards an end-to-end system for querying inconsistent KBs, we present a preliminary implementation and experimental evaluation of the framework, which employs answer set programming to evaluate the preference rules, apply the desired cycle resolution techniques to obtain a priority relation, and answer queries under prioritized-repair semantics.

## ID 506 | Label 2 | kr/2025
Reasoning About Knowledge on Regular Expressions Is 2EXPTIME-Complete.
Own held-out active rank 118/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: 10.24963/kr.2025/35; authors: Avijeet Ghosh, Sujata Ghosh, François Schwarzentruber
Source: https://doi.org/10.24963/kr.2025/35; flags: ; version: not_established_by_this_metadata_audit
Logics for reasoning about knowledge and actions have seen many applications in various domains of multi-agent systems, including epistemic planning. Change of knowledge based on observations about the surroundings forms a key aspect in such planning scenarios. Public Observation Logic (POL) is a variant of public announcement logic for reasoning about knowledge that gets updated based on public observations. Each state in an epistemic (Kripke) model is equipped with a set of expected observations. These states evolve as the expectations get matched with the actual observations. In this work, we prove that the satisfiability problem of POL is 2EXPTIME-complete.

## ID 519 | Label 5 | kr/2025
Non-deterministic Action Reversibility: Complexity Results.
Own held-out active rank 379/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: 10.24963/kr.2025/45; authors: Jakub Med, Michael Morak, Lukáš Chrpa, Wolfgang Faber
Source: https://doi.org/10.24963/kr.2025/45; flags: ; version: not_established_by_this_metadata_audit
With the recent interest in the reversibility of action effects, i.e., whether the effects of the action can be undone by applying other actions, the question arose how hard it is to reverse an action in a non-deterministic domain. With the use of phi-reversibility, the paper investigates the computational complexity of weak and strong non-deterministic action reversibility in fully observable non-deterministic domains, showing PSPACE-completeness for all weak variants in question and EXP-hardness and EXP, or NEXP memberships for strong variants.

## ID 558 | Label 5 | kr/2024
Explaining Reasoning Results for OWL Ontologies with Evee.
Own held-out active rank 52/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: 10.24963/kr.2024/67; authors: Christian Alrabbaa, Stefan Borgwardt, Tom Friese, Anke Hirsch, Nina Knieriemen, Patrick Koopmann, Alisa Kovtunova, Antonio Krüger, Alexej Popovič, Ida Siahaan
Source: https://doi.org/10.24963/kr.2024/67; flags: ; version: not_established_by_this_metadata_audit
One of the advantages of formalizing domain knowledge in OWL ontologies is that one can use reasoning systems to infer implicit information automatically. However, it is not always straightforward to understand why certain entailments are inferred, and others are not. The popular ontology editor Protégé offers two explanation services to deal with this issue: justifications for OWL 2 DL ontologies, and proofs generated by the reasoner ELK for lightweight OWL 2 EL ontologies. Since justifications are often insufficient for explaining inferences, there is thus only little tool support for more comprehensive explanations in expressive ontology languages, and there is no tool support at all to explain why something was not derived. In this paper, we present Evee, a Java library and a collection of plug-ins for Protégé that offers advanced explanation services for both inferred and missing entailments. Evee explains inferred entailments using proofs in description logics up to ALCH. Missing entailments can be explained using counterexamples and abduction. We evaluated the effectiveness and the interface design of our plug-ins with description logic experts, ontology engineers, and students in two user studies. In these experiments, we were able to not only validate the tool but also gather feedback and insights to improve the existing designs.

## ID 588 | Label 5 | kr/2024
LLASP: Fine-tuning Large Language Models for Answer Set Programming.
Own held-out active rank 9/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: 10.24963/kr.2024/78; authors: Erica Coppolillo, Francesco Calimeri, Giuseppe Manco, Simona Perri, Francesco Ricca
Source: https://doi.org/10.24963/kr.2024/78; flags: ; version: not_established_by_this_metadata_audit
Recently, Large Language Models (LLMs) have showcased their potential in various natural language processing tasks, including code generation. However, while significant progress has been made in adapting LLMs to generate code for several imperative programming languages and tasks, there remains a notable gap in their application to declarative formalisms, such as Answer Set Programming (ASP). In this paper, we move a step towards exploring the capabilities of LLMs for ASP code generation. First, we perform a systematic evaluation of several state-of-the-art LLMs. Despite their power in terms of number of parameters, training data and computational resources, empirical results demonstrate inadequate performances in generating correct ASP programs. Therefore, we propose LLASP, a fine-tuned lightweight model specifically trained to encode fundamental ASP program patterns. To this aim, we create an ad-hoc dataset covering a wide variety of fundamental problem specifications that can be encoded in ASP. Our experiments demonstrate that the quality of ASP programs generated by LLASP is remarkable. This holds true not only when compared to the non-fine-tuned counterpart but also when compared to the majority of eager LLM candidates, particularly from a semantic perspective. All the code and data used to perform the experiments are publicly available: https://github.com/EricaCoppolillo/LLASP.

## ID 611 | Label 4 | kr/2024
Unique Characterisability and Learnability of Temporal Queries Mediated by an Ontology.
Own held-out active rank 63/284 in outer-0 (not a training prediction in a query's fold).
Original identifier: 10.24963/kr.2024/46; authors: Jean Christoph Jung, Vladislav Ryzhikov, Frank Wolter, Michael Zakharyaschev
Source: https://doi.org/10.24963/kr.2024/46; flags: ; version: not_established_by_this_metadata_audit
Algorithms for learning database queries from examples and unique characterisations of queries by examples are prominent starting points for developing automated support for query explanation and construction. We investigate how far recent results and techniques on learning and unique characterisations of atemporal queries mediated by an ontology can be extended to temporal data and queries. Based on a systematic review of the relevant approaches in the atemporal case, we obtain general transfer results identifying conditions under which temporal queries composed of atemporal ones are (polynomially) learnable and uniquely characterisable.

## ID 648 | Label 2 | kr/2023
Explaining Agent Behaviour via Causal Analysis of Mental States.
Own held-out active rank 45/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/7f36ce3bd2005c89d2c1546744bf68d2fed47173; authors: 
Source: https://ceur-ws.org/Vol-3548/paper7.pdf; flags: ; version: not_established_by_this_metadata_audit
This paper extends previous work on rational agents and epistemic causation in the situation calculus to devise an explanatory framework. It incorporates agents’ prioritized goals and intentions, utilizes a black-box goal recognition module, and accommodates causal analysis of observed effects involving knowledge and intentions, caused by knowledge-producing and intention-altering actions, respectively. Leveraging an action theory and mental state formalization, it then illustrates –through a theory of mind-grounded model of explanation– that, in contrast to purely machine learning-based systems, knowledge representation-based systems might indeed be more suitable for generating explanations of observed behaviour.

## ID 649 | Label 4 | kr/2023
ExACT Explainable Clustering: Unravelling the Intricacies of Cluster Formation.
Own held-out active rank 90/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/9434f58b8a5f5c57951ff31ae31b49517837b2cf; authors: M. Z. Naser, Ahmad Z. Naser
Source: https://ceur-ws.org/Vol-3548/paper3.pdf; flags: ; version: not_established_by_this_metadata_audit
Cluster assignments, in particular the deep clustering ones, are often hard to explain, partially because they depend on all the features of the data in a complicated way, so it is difficult to determine why a particular row of data is classified in a particular bucket. This opaqueness makes their predictions not trustable, as for many predictors based on black boxes. This paper aims to tackle the aforementioned issues by introducing the design and implementation of ExACT, a new explainable clustering algorithm based on the induction of decision trees and performing hypercubic approximations of the input feature space in order to provide output human-interpretable clusters. Furthermore, ExACT is versatile enough to perform explainable classification and regression as well, as demonstrated in this work, proving to be a competitive alternative to existing analogous algorithms.

## ID 650 | Label 4 | kr/2023
On Simple Expectations and Observations of Intelligent Agents: A Complexity Study.
Own held-out active rank 154/284 in outer-0 (not a training prediction in a query's fold).
Original identifier: 10.24963/kr.2023/14; authors: Sourav Chakraborty, Avijeet Ghosh, Sujata Ghosh, François Schwarzentruber
Source: https://doi.org/10.24963/kr.2023/14; flags: ; version: not_established_by_this_metadata_audit
Public observation logic (POL) reasons about agent expectations and agent observations in various real world situations. The expectations of agents take shape based on certain protocols about the world around and they remove those possible scenarios where their exceptions and observations do not match. This in turn influences the epistemic reasoning of these agents. In this work, we study the computational complexity of the satisfaction problems of various fragments of POL. In the process, we also highlight the inevitable link that these fragments have with the well-studied Public announcement logic.

## ID 664 | Label 5 | kr/2023
On Conflict-free Labellings - Realizability, Construction and Patterns of Redundancy.
Own held-out active rank 336/284 in outer-0 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/2a9bdb8c48b7619e6971f654b06787826ebcfa97; authors: Ringo Baumann, Anne-Marie Heine
Source: https://doi.org/10.24963/kr.2023/70; flags: ; version: not_established_by_this_metadata_audit
The paper deals with the topic of realizability in abstract argumentation. More precisely, we consider the most basic kind of labellings, so-called conflict-free labellings. The understanding of these labellings is essential as any mature labelling-based semantics selects its output among these labellings. We show how to decide whether a given set of labellings is the conflict-free outcome of a certain Dungean framework. To this end we introduce several new criteria like L-tightness, reject-witness and reject-compositionality. These properties play a decisive role in the central characterization theorem. Moreover, we present a construction method, showing how to realize a conflict-free realizable labelling-set. Finally, we study the representational freedom in case of such labellings. This leads to an uniqueness result for a certain sub-class and a surprising connection to strong equivalence in case of extension-based semantics.

## ID 702 | Label 5 | kr/2023
Leveraging Large Language Models to Generate Answer Set Programs.
Own held-out active rank 5/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: 10.24963/kr.2023/37; authors: Adam Ishay, Zhun Yang, Joohyung Lee
Source: https://doi.org/10.24963/kr.2023/37; flags: ; version: not_established_by_this_metadata_audit
Large language models (LLMs), such as GPT-3 and GPT-4, have demonstrated exceptional performance in various natural language processing tasks and have shown the ability to solve certain reasoning problems. However, their reasoning capabilities are limited and relatively shallow, despite the application of various prompting techniques. In contrast, formal logic is adept at handling complex reasoning, but translating natural language descriptions into formal logic is a challenging task that non-experts struggle with. This paper proposes a neuro-symbolic method that combines the strengths of large language models and answer set programming. Specifically, we employ an LLM to transform natural language descriptions of logic puzzles into answer set programs. We carefully design prompts for an LLM to convert natural language descriptions into answer set programs in a step by step manner. Surprisingly, with just a few in-context learning examples, LLMs can generate reasonably complex answer set programs. The majority of errors made are relatively simple and can be easily corrected by humans, thus enabling LLMs to effectively assist in the creation of answer set programs.

## ID 728 | Label 4 | kr/2023
Explainable Clustering with CREAM.
Own held-out active rank 42/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: 10.24963/kr.2023/58; authors: Federico Sabbatini, Roberta Calegari
Source: https://doi.org/10.24963/kr.2023/58; flags: ; version: not_established_by_this_metadata_audit
This paper proposes CREAM, a new explainable clustering technique based on decision tree induction, providing human-interpretable clusters by performing hypercubic approximations of the input feature space. CREAM may also be applied to data sets describing classification and regression tasks, given that the algorithm discriminates amongst input and output features. We also present OrCHiD, an automated tuning procedure to select the optimum CREAM parameter. Experiments demonstrating the effectiveness of CREAM in clustering, classification, and regression tasks are reported here, in comparison with other state-of-the-art techniques used as benchmarks.

## ID 752 | Label 2 | kr/2022
Pushing Optimal ABox Repair from EL Towards More Expressive Horn-DLs.
Own held-out active rank 292/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/e8e184a6782dfb98bbbd17640a8944d740fd1619; authors: , Franz Baader, Francesco Kriegel, 
Source: https://doi.org/10.24963/kr.2022/3; flags: ; version: not_established_by_this_metadata_audit
Ontologies based on Description Logic (DL) represent general background knowledge in a terminology (TBox) and the actual data in an ABox. DL systems can then be used to compute consequences (such as answers to certain queries) from an ontology consisting of a TBox and an ABox. Since both human-made and machine-learned data sets may contain errors, which manifest themselves as unintuitive or obviously incorrect consequences, repairing DL-based ontologies in the sense of removing such unwanted consequences is an important topic in DL research. Most of the repair approaches described in the literature produce repairs that are not optimal, in the sense that they do not guarantee that only a minimal set of consequences is removed. In a series of papers, we have developed an approach for computing optimal repairs, starting with the restricted setting of an EL instance store, extending this to the more general setting of a quantified ABox (where some individuals may be anonymous), and then adding a static EL TBox. Here, we extend the expressivity of the underlying DL considerably, by adding nominals, inverse roles, regular role inclusions and the bottom concept to EL, which yields a fragment of the well-known DL Horn-SROIQ. The ideas underlying our repair approach still apply to this DL, though several non-trivial extensions are needed to deal with the new constructors and axioms. The developed repair approach can also be used to treat unwanted consequences expressed by certain conjunctive queries or regular path queries, and to handle Horn-ALCOI TBoxes with regular role inclusions.

## ID 782 | Label 2 | kr/2022
Dynamic Deontic Logic for Permitted Announcements.
Own held-out active rank 198/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: 10.24963/kr.2022/23; authors: Xu Li, Dov Gabbay, Réka Markovich
Source: https://doi.org/10.24963/kr.2022/23; flags: ; version: not_established_by_this_metadata_audit
In this paper, we introduce and study a dynamic deontic logic for permitted announcements. In our logic framework, it is permitted to announce something if announcing it would not lead to forbidden knowledge. It is shown that the logic is not compact, and we propose a sound and weakly complete Hilbert-style axiomatisation. We also study the computational complexity of the model checking problem and the decidability of the satisfiability problem. Finally, we introduce a neighbourhood semantics with a strongly complete axiomatisation.

## ID 831 | Label 2 | kr/2021
Universal and Uniform Action Reversibility.
Own held-out active rank 296/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: 10.24963/kr.2021/63; authors: Lukáš Chrpa, Wolfgang Faber, Michael Morak
Source: https://doi.org/10.24963/kr.2021/63; flags: ; version: not_established_by_this_metadata_audit
The problem of action reversibility studies whether effects of a given action can be reversed (or undone) by a sequence of (other) actions. For example, actions whose effects can be reversed cannot lead to dead-ends. In the usual settings, the problem of action reversibility is PSPACE-complete, that is, as hard as deciding plan existence. In this paper, we focus on subclasses of the action reversibility problem, universal and uniform action reversibility, where the former considers all states in which the action in question is applicable, while the latter requires a single reverting action sequence, independent of the considered states. Specifically, we study the relations between projection abstractions and the subclasses of the action reversibility problem and we show that universal uniform reversibility of a given action can be decided on projection consisting of only the variables present in the schema of the action in question.

## ID 916 | Label 1 | kr/2020
Comparing Weak Admissibility Semantics to their Dung-style Counterparts - Reduct, Modularization, and Strong Equivalence in Abstract Argumentation.
Own held-out active rank 291/284 in outer-1 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/ea48a7b175421a9be98dafff471796039a8931b3; authors: Ringo Baumann, Gerhard Brewka, Markus Ulbricht
Source: https://doi.org/10.24963/kr.2020/9; flags: ; version: not_established_by_this_metadata_audit
Semantics based on weak admissibility were recently introduced to overcome a problem with self-defeating arguments that has not been solved for more than 25 years. The recursive definition of weak admissibility mainly relies on the notion of a reduct regarding a set E which only contains arguments which are neither in E, nor attacked by E. At first glance the reduct seems to be tailored for the weaker versions of Dung-style semantics only. In this paper we show that standard Dung semantics can be naturally reformulated using the reduct revealing that this concept is already implicit. We further identify a new abstract principle for semantics, so-called modularization describing how to obtain further extensions given an initial one. Its importance for the study of abstract argumentation semantics is shown by its ability to alternatively characterize classical and non-classical semantics. Moreover, we tackle the notion of strong equivalence via characterizing kernels and give a complete classification of the weak versions regarding well-known properties and postulates known from the literature.

## ID 938 | Label 5 | kr/2020
Towards an Inductive Logic Programming Approach for Explaining Black-Box Preference Learning Systems.
Own held-out active rank 22/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: 10.24963/kr.2020/88; authors: Fabio A. D'Asaro, Matteo Spezialetti, Luca Raggioli, Silvia Rossi
Source: https://doi.org/10.24963/kr.2020/88; flags: ; version: not_established_by_this_metadata_audit
In this paper we advocate the use of Inductive Logic Programming as a device for explaining black-box models, e.g. Support Vector Machines (SVMs), when they are used to learn user preferences. We present a case study where we use the ILP system ILASP to explain the output of SVM classifiers trained on preference datasets. Explanations are produced in terms of weak constraints, which can be easily understood by humans. We use ILASP both as a global and a local approximator for SVMs, score its fidelity, and discuss how its output can prove useful e.g. for interactive learning tasks and for identifying unwanted biases when the original dataset is not available. Finally, we highlight directions for further work and discuss relevant application areas.

## ID 960 | Label 2 | kr/2020
Plausible Reasoning about EL-Ontologies using Concept Interpolation.
Own held-out active rank 56/284 in outer-0 (not a training prediction in a query's fold).
Original identifier: 10.24963/kr.2020/51; authors: Yazmín Ibáñez-García, Víctor Gutiérrez-Basulto, Steven Schockaert
Source: https://doi.org/10.24963/kr.2020/51; flags: ; version: not_established_by_this_metadata_audit
Description logics (DLs) are standard knowledge representation languages for modelling ontologies, i.e. knowledge about concepts and the relations between them. Unfortunately, DL ontologies are difficult to learn from data and time-consuming to encode manually. As a result, ontologies for broad domains are almost inevitably incomplete. In recent years, several data-driven approaches have been proposed for automatically extending such ontologies. One family of methods rely on characterizations of concepts that are derived from text descriptions. While such characterizations do not capture ontological knowledge directly, they encode information about the similarity between different concepts that can be exploited for filling in the gaps in existing ontologies. To this end, several inductive inference mechanisms have already been proposed, but these have been defined and used in a heuristic fashion. In this paper, we instead propose an inductive inference mechanism which is based on a clear model-theoretic semantics, and can thus be tightly integrated with standard deductive reasoning. We particularly focus on interpolation, a powerful commonsense reasoning mechanism which is closely related to cognitive models of category-based induction. Apart from the formalization of the underlying semantics, as our main technical contribution we provide computational complexity bounds for reasoning in EL with this interpolation mechanism.

## ID 978 | Label 4 | kr/2020
On the Reversibility of Actions in Planning.
Own held-out active rank 152/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: 10.24963/kr.2020/65; authors: Michael Morak, Lukas Chrpa, Wolfgang Faber, Daniel Fišer
Source: https://doi.org/10.24963/kr.2020/65; flags: ; version: not_established_by_this_metadata_audit
Checking whether action effects can be undone is an important question for determining, for instance, whether a planning task has dead-ends. In this paper, we investigate the reversibility of actions, that is, when the effects of an action can be reverted by applying other actions, in order to return to the original state. We propose a broad notion of reversibility that generalizes previously defined versions and investigate interesting properties and relevant restrictions. In particular, we propose the concept of uniform reversibility that guarantees that an action can be reverted independently of the state in which the action was applied, using a so-called reverse plan. In addition, we perform an in-depth investigation of the computational complexity of deciding action reversibility. We show that reversibility checking with polynomial-length reverse plans is harder than polynomial-length planning and that, in case of unrestricted plan length, the PSPACE-hardness of planning is inherited. In order to deal with the high complexity of solving these tasks, we then propose several incomplete algorithms that may be used to compute reverse plans for a relevant subset of states.

## ID 1005 | Label 5 | kr/2019
Explainable Machine Learning for Modeling of Early Postoperative Mortality in Lung Cancer.
Own held-out active rank 37/284 in outer-0 (not a training prediction in a query's fold).
Original identifier: 10.1007/978-3-030-37446-4_13; authors: Katarzyna Kobylińska, Tomasz Mikołajczyk, Mariusz Adamek, Tadeusz Orłowski, Przemysław Biecek
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 1026 | Label 2 | kr/2019
Horizontal SCA Attack using Machine Learning Algorithms.
Own held-out active rank 260/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/558de983826e98936e0bb0359453066c8bad5c62; authors: 
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 1029 | Label 1 | kr/2019
Crypto (engineering) at Mozilla.
Own held-out active rank 338/284 in outer-0 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/d209b5d2a23b1291f2d326b63f1940fb5fcffa55; authors: 
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 1041 | Label 4 | kr/2019
Intelligent Clustering as a Means to Improve K-means Based Horizontal Attacks.
Own held-out active rank 337/284 in outer-1 (not a training prediction in a query's fold).
Original identifier: 10.1109/pimrcw.2019.8880831; authors: Yauhen Varabei, Ievgen Kabin, Zoya Dyka, Dan Klann, Peter Langendoerfer
Source: https://openalex.org/W2982227075; flags: ; version: not_established_by_this_metadata_audit
Machine learning approaches have a high potential for improving the success rate of side channel analysis attacks. In this paper we present horizontal side channel analysis attacks against three crypto-implementations suffering from different levels of leakage using a single power and a single electromagnetic trace. We show the effectivity of attacks using k-means as analysis tool. In addition we introduce a new approach that we call intelligent clustering that enables attackers to select the start centroids in such a way that the ability of k-means to extract the key bits is increased up to 38.56 % compared to k-means starting the farthest neighbors centroids and up to 66.66 % compared to the mean correctness for k-means starting with random centroids.

## ID 1055 | Label 4 | kr/2018
Preference Relations by Approximation.
Own held-out active rank 146/284 in outer-1 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/a879928e33928eeef6c5d3bef317a9eba9b11ba3; authors: Qian Qi
Source: https://cdn.aaai.org/ocs/18001/18001-78618-1-PB.pdf; flags: corpus_verified_dehyphenation;unicode_or_entity_repair; version: not_established_by_this_metadata_audit
Declarative languages for knowledge representation and reasoning provide constructs to define preference relations over the set of possible interpretations, so that preferred models represent optimal solutions of the encoded problem. We introduce the notion of approximation for replacing preference relations with stronger preference relations, that is, relations comparing more pairs of interpretations. Our aim is to accelerate the computation of a non-empty subset of the optimal solutions by means of highly specialized algorithms. We implement our approach in Answer Set Programming (ASP), where problems involving quantitative and qualitative preference relations can be addressed by ASPRIN , implementing a generic optimization algorithm. Unlike this, chains of approximations allow us to reduce several preference relations to the preference relations associated with ASP’s native weak constraints and heuristic directives. In this way,ASPRIN can now take advantage of several highly optimized algorithms implemented by ASP solvers for computing optimal solutions.

## ID 1088 | Label 3 | kr/2018
Argumentation for Reasoning with Conflicting Clinical Guidelines and Preferences.
Own held-out active rank 154/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/e23d98f1e12528de5298416b7037d012fc97e7b4; authors: Kristijonas Čyras, Tiago Oliveira, Amin Karamlou, Francesca Toni
Source: https://cdn.aaai.org/ocs/18022/18022-78693-1-PB.pdf; flags: corpus_verified_dehyphenation;unicode_or_entity_repair; version: not_established_by_this_metadata_audit
We propose to use two structured argumentation formalisms, assumption-driven ABA+ and goal-driven ASPIC-G, to enable automated patient-centric medical reasoning with interacting clinical guideline recommendations, patient-specific conditions and preferences over recommendations and goals.

## ID 1091 | Label 1 | kr/2018
ExactLearner: A Tool for Exact Learning of EL Ontologies.
Own held-out active rank 29/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/8193d76d4872ef25a522be0baabba71c52971e8e; authors: Boris Konev, Ana Ozaki, Frank Wolter
Source: https://cdn.aaai.org/ocs/18006/18006-78662-1-PB.pdf; flags: corpus_verified_dehyphenation; version: not_established_by_this_metadata_audit
We present ExactLearner, a tool for exactly learning and teachingELterminologies. The learning protocol follows An- gluin’s exact learning model, where an ontology engineer tries to identify an ontology by interacting with a domain expert by asking queries. We implement the learning process as a question-answer game between two components of our system, the learner and the teacher. We evaluate Ex- actLearner’s performance onEL ontologies from the Oxford ontology repository and demonstrate that despite the algorithm being exponential, it successfully terminates for small and medium size ontologies. We investigate the impact of various learner and teacher features and identify those most useful for learning.

## ID 1092 | Label 4 | kr/2018
Constructive Logic Covers Argumentation and Logic Programming.
Own held-out active rank 56/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/2eb50b73700401b8cb812ccc721b477fda7d1515; authors: Phan Minh Dung
Source: https://cdn.aaai.org/ocs/18009/18009-78633-1-PB.pdf; flags: corpus_verified_dehyphenation;unicode_or_entity_repair; version: not_established_by_this_metadata_audit
In this work, we show that both logic programming and abstract argumentation frameworks can be interpreted in terms of Nelson’s constructive logic N4. We do so by formalising, in this logic, two principles that we call non-contradictory inference and strengthened closed world assumption: the first states that no belief can be held based on contradictory evidence while the later forces both unknown and contradictory evidence to be regarded as false. Using these principles, both logic programming and abstract argumentation frameworks are translated into constructive logic in a modular way and using the object language. Logic programming implication and abstract argumentation supports become, in the translation, a new implication connective following the non-contradictory inference principle. Attacks are then represented by combining this new implication with strong negation.

## ID 1115 | Label 2 | kr/2018
Towards an Argumentation System for Supporting Patients in Self-Managing Their Chronic Conditions.
Own held-out active rank 283/284 in outer-1 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/434b30d074c5026ae2c7e05a0faf4179baa2c656; authors: Vivien Coates
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 1146 | Label 1 | kr/2018
iCon: A Diagrammatic Theorem Prover for Ontologies.
Own held-out active rank 61/284 in outer-1 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/ca69571b8dd3a4f70fd49e872ded6abe6e40acec; authors: Daniel Winterstein, Alan Bundy, Corin Gurr
Source: https://cdn.aaai.org/ocs/18027/18027-78641-1-PB.pdf; flags: corpus_verified_dehyphenation;unicode_or_entity_repair; version: not_established_by_this_metadata_audit
Concept diagrams form a visual language that is aimed at non-experts for the specification of ontologies and reasoning about them. Empirical evidence suggests that they are more accessible to ontology users than symbolic notations typically used (e.g., DL, OWL). Here, we report on iCon, an interactive theorem prover for concept diagrams that allows reasoning about ontologies diagrammatically. The input to iCon is a theorem that needs proving to establish how an entailment, in an ontology that needs debugging, is caused by a minimal set of axioms. Such a minimal set of axioms is called an entailment justification. Carrying out inference in iCon provides a diagrammatic proof (i.e., explanation) that shows how the axioms in an entailment justification give rise to the entailment under investigation. iCon proofs are formally verified and guaranteed to be correct.

## ID 1181 | Label 1 | kr/2018
Proceedings of the Joint Proceedings of Reasoning with Ambiguous and Conflicting Evidence and Recommendations in Medicine (MedRACER 2018) and the 3rd International Workshop on Ontology Modularity, Contextuality, and Evolution (WOMoCoE 2018) co-located with the 16th International Conference on Principles of Knowledge Representation and Reasoning (KR 2018), Tempe, Arizona, USA, October 29th, 2018.
Own held-out active rank 246/284 in outer-0 (not a training prediction in a query's fold).
Original identifier: https://ceur-ws.org/Vol-3799/abstract2GDE24.pdf; authors: Gianluca Torta, Liliana Ardissono, Marco Corona, Luigi La Riccia, Angioletta Voghera
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 1184 | Label 1 | kr/2017
Knowledge Representation for Health Care - HEC 2016 International Joint Workshop, KR4HC/ProHealth 2016, Munich, Germany, September 2, 2016, Revised Selected Papers
Own held-out active rank 247/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/1210bc26acb2742f28cd6645b1d682144889261b; authors: 
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 1198 | Label 3 | kr/2016
Characterizing Equivalence Notions for Labelling-Based Semantics.
Own held-out active rank 318/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/f40865473c2afb9053c92eb3469868721a04ed80; authors: 
Source: https://cdn.aaai.org/ocs/12836/12836-57529-1-PB.pdf; flags: corpus_verified_dehyphenation;unicode_or_entity_repair; version: not_established_by_this_metadata_audit
A central question in knowledge representation is the following: given some knowledge representation formalism, is it possible, and if so how, to simplify parts of a knowledge base without affecting its meaning, even in the light of additional information? The term strong equivalence was coined in the literature, i.e. strongly equivalent knowledge bases can be locally replaced by each other in a bigger theory without changing the semantics of the latter. In contrast to classical (monotone) logics where standard and strong equivalence coincide, it is possible to find ordinary but not strongly equivalent objects for any nonmonotonic formalism available in the literature. This paper addresses these questions in the context of abstract argumentation theory. Much effort has been spent to characterize several argumentation tailored equivalence notions w.r.t. extension-based semantics. In recent times labelling-based semantics have received increasing attention, for example in connection with algorithms computing extensions, proof procedures, dialogue games, dynamics in argumentation as well as belief revision in general. Of course, equivalence notions allowing for replacements are of high interest for the mentioned topics. In this paper we provide kernel-based characterization theorems for semantics based on complete labellings as well as admissible labellings w.r.t. eight different equivalence notions including the aforementioned most prominent one, namely strong equivalence.

## ID 1199 | Label 4 | kr/2016
An Abstract Logical Approach to Characterizing Strong Equivalence in Logic-based Knowledge Representation Formalisms.
Own held-out active rank 82/284 in outer-0 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/85c30e434a2d81f61bb16981cccdda94d3766ee9; authors: Ringo Baumann, Hannes Strass
Source: https://cdn.aaai.org/ocs/12834/12834-57581-1-PB.pdf; flags: corpus_verified_dehyphenation;unicode_or_entity_repair; version: not_established_by_this_metadata_audit
We consider knowledge representation (KR) formalisms as collections of finite knowledge bases with a model-theoretic semantics. In this setting, we show that for every KR formalism there is a formalism that characterizes strong equivalence in the original formalism, that is unique up to isomorphism and that has a model theory similar to classical logic.

## ID 1220 | Label 2 | kr/2016
ABA+: Assumption-Based Argumentation with Preferences.
Own held-out active rank 179/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/1a856729fc870ebb65bac354e662aaadcf5588b3; authors: Ofer Arieli, Jesse Heyninck
Source: http://arxiv.org/abs/1610.03024v2; flags: authors_disagree_review; version: v2
We present ABA+, a new approach to handling preferences in a well known structured argumentation formalism, Assumption-Based Argumentation (ABA). In ABA+, preference information given over assumptions is incorporated directly into the attack relation, thus resulting in attack reversal. ABA+ conservatively extends ABA and exhibits various desirable features regarding relationship among argumentation semantics as well as preference handling. We also introduce Weak Contraposition, a principle concerning reasoning with rules and preferences that relaxes the standard principle of contraposition, while guaranteeing additional desirable features for ABA+.

## ID 1269 | Label 1 | lpnmr/2025
Logic Programming and Nonmonotonic Reasoning - 17th International Conference, LPNMR 2024, Dallas, TX, USA, October 11-14, 2024, Proceedings
Own held-out active rank 360/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/76c6f5815db05a30a06023a4a29701939d467586; authors: 
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 1326 | Label 4 | lpnmr/2022
Reasoning About Actions with EL Ontologies and Temporal Answer Sets for DLTL.
Own held-out active rank 77/284 in outer-1 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/4ff1eb2c51e205d95577bea8ecf75f496ea54031; authors: Laura Giordano, Alberto Martelli, Daniele Theseider Dupré
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 1369 | Label 4 | lpnmr/2019
Argumentation-Based Explanations for Answer Sets Using ADF.
Own held-out active rank 16/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: 10.1007/978-3-030-20528-7_8; authors: Lena Rolf, Gabriele Kern-Isberner, Gerhard Brewka
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 1466 | Label 5 | cav/2025
Space Explanations of Neural Network Classification.
Own held-out active rank 6/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/6041a831b245d4e809ff435adaa6232bc5db104a; authors: , Bin Wang
Source: https://doi.org/10.1007/978-3-031-98682-6_15; flags: abstract_prefix_removed;authors_disagree_review; version: not_established_by_this_metadata_audit
We present a novel logic-based concept called Space Explanations for classifying neural networks that gives provable guarantees of the behavior of the network in continuous areas of the input feature space. To automatically generate space explanations, we leverage a range of flexible Craig interpolation algorithms and unsatisfiable core generation. Based on real-life case studies, ranging from small to medium to large size, we demonstrate that the generated explanations are more meaningful than those computed by state-of-the-art.

## ID 1544 | Label 4 | cav/2024
Guiding Enumerative Program Synthesis with Large Language Models.
Own held-out active rank 126/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/75bf5432ad95cd07b2d600b91d57cbcd4255befe; authors: Yixuan Li, Julian Parsert, Elizabeth Polgreen
Source: https://doi.org/10.1007/978-3-031-65630-9_15; flags: abstract_prefix_removed; version: not_established_by_this_metadata_audit
Pre-trained Large Language Models (LLMs) are beginning to dominate the discourse around automatic code generation with natural language specifications. In contrast, the best-performing synthesizers in the domain of formal synthesis with precise logical specifications are still based on enumerative algorithms. In this paper, we evaluate the abilities of LLMs to solve formal synthesis benchmarks by carefully crafting a library of prompts for the domain. When one-shot synthesis fails, we propose a novel enumerative synthesis algorithm, which integrates calls to an LLM into a weighted probabilistic search. This allows the synthesizer to provide the LLM with information about the progress of the enumerator, and the LLM to provide the enumerator with syntactic guidance in an iterative loop. We evaluate our techniques on benchmarks from the Syntax-Guided Synthesis (SyGuS) competition. We find that GPT-3.5 as a stand-alone tool for formal synthesis is easily outperformed by state-of-the-art formal synthesis algorithms, but our approach integrating the LLM into an enumerative synthesis algorithm shows significant performance gains over both the LLM and the enumerative synthesizer alone and the winning SyGuS competition tool.

## ID 1571 | Label 4 | cav/2024
Marabou 2.0: A Versatile Formal Analyzer of Neural Networks.
Own held-out active rank 15/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/c2c57792b435ff919c2502d3f4290ad661e78ed1; authors: Haoze Wu, Omri Isac, Aleksandar Zeljić, Teruhiro Tagomori, Matthew Daggitt, Wen Kokke, Idan Refaeli, Guy Amir, Kyle Julian, Shahaf Bassan, Pei Huang, Ori Lahav, Min Wu, Min Zhang, Ekaterina Komendantskaya, Guy Katz, Clark Barrett
Source: https://doi.org/10.1007/978-3-031-65630-9_13; flags: abstract_prefix_removed; version: not_established_by_this_metadata_audit
This paper serves as a comprehensive system description of version 2.0 of the Marabou framework for formal analysis of neural networks. We discuss the tool’s architectural design and highlight the major features and components introduced since its initial release.

## ID 1634 | Label 2 | cav/2023
Fast Termination and Workflow Nets.
Own held-out active rank 221/284 in outer-0 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/59e29b423c2d666d353dcd4aebd10f96cf42aeda; authors: Piotr Hofman, Filip Mazowiecki, Philip Offtermatt
Source: https://doi.org/10.1007/978-3-031-37706-8_7; flags: abstract_prefix_removed; version: not_established_by_this_metadata_audit
Petri nets are an established model of concurrency. A Petri net is terminating if for every initial marking there is a uniform bound on the length of all possible runs. Recent work on the termination of Petri nets suggests that, in general, practical models should terminate fast, i.e. in polynomial time. In this paper we focus on the termination of workflow nets, an established variant of Petri nets used for modelling business processes. We partially confirm the intuition on fast termination by showing a dichotomy: workflow nets are either non-terminating or they terminate in linear time. The central problem for workflow nets is to verify a correctness notion called soundness. In this paper we are interested in generalised soundness which, unlike other variants of soundness, preserves desirable properties like composition. We prove that verifying generalised soundness is coNP-complete for terminating workflow nets. In general the problem is PSPACE-complete, thus intractable. We utilize insights from the coNP upper bound to implement a procedure for generalised soundness using MILP solvers. Our novel approach is a semi-procedure in general, but is complete on the rich class of terminating workflow nets, which contains around 90% of benchmarks in a widely-used benchmark suite. The previous state-of-the-art approach for the problem is a different semi-procedure which is complete on the incomparable class of so-called free-choice workflow nets, thus our implementation improves on and complements the state-of-the-art. Lastly, we analyse a variant of termination time that allows parallelism. This is a natural extension, as workflow nets are a concurrent model by design, but the prior termination time analysis assumes sequential behavior of the workflow net. The sequential and parallel termination times can be seen as upper and lower bounds on the time a process represented as a workflow net needs to be executed. In our experimental section we show that on some benchmarks the two bounds differ significantly, which agrees with the intuition that parallelism is inherent to workflow nets.

## ID 1661 | Label 3 | cav/2023
Boolean Abstractions for Realizability Modulo Theories.
Own held-out active rank 252/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/776ea744479c61426ece570ee2de0d2ee571c028; authors: Andoni Rodríguez, César Sánchez
Source: https://doi.org/10.1007/978-3-031-37709-9_15; flags: abstract_prefix_removed; version: not_established_by_this_metadata_audit
In this paper, we address the problem of the (reactive) realizability of specifications of theories richer than Booleans, including arithmetic theories. Our approach transforms theory specifications into purely Boolean specifications by (1) substituting theory literals by Boolean variables, and (2) computing an additional Boolean requirement that captures the dependencies between the new variables imposed by the literals. The resulting specification can be passed to existing Boolean off-the-shelf realizability tools, and is realizable if and only if the original specification is realizable. The first contribution is a brute-force version of our method, which requires a number of SMT queries that is doubly exponential in the number of input literals. Then, we present a faster method that exploits a nested encoding of the search for the extra requirement and uses SAT solving for faster traversing the search space and uses SMT queries internally. Another contribution is a prototype in Z3-Python. Finally, we report an empirical evaluation using specifications inspired in real industrial cases. To the best of our knowledge, this is the first method that succeeds in non-Boolean LTL realizability.

## ID 1707 | Label 4 | cav/2022
Explaining Hyperproperty Violations.
Own held-out active rank 111/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: 10.1007/978-3-031-13185-1_20; authors: Norine Coenen, Raimund Dachselt, Bernd Finkbeiner, Hadar Frenkel, Christopher Hahn, Tom Horak, Niklas Metzger, Julian Siber
Source: https://doi.org/10.1007/978-3-031-13185-1_20; flags: abstract_prefix_removed; version: not_established_by_this_metadata_audit
Hyperproperties relate multiple computation traces to each other. Model checkers for hyperproperties thus return, in case a system model violates the specification, a set of traces as a counterexample. Fixing the erroneous relations between traces in the system that led to the counterexample is a difficult manual effort that highly benefits from additional explanations. In this paper, we present an explanation method for counterexamples to hyperproperties described in the specification logic HyperLTL. We extend Halpern and Pearl’s definition of actual causality to sets of traces witnessing the violation of a HyperLTL formula, which allows us to identify the events that caused the violation. We report on the implementation of our method and show that it significantly improves on previous approaches for analyzing counterexamples returned by HyperLTL model checkers.

## ID 1727 | Label 1 | cav/2022
Trainify: A CEGAR-Driven Training and Verification Framework for Safe Deep Reinforcement Learning.
Own held-out active rank 56/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/afd30d7c00cce7a8d809c5c5ab5d7b7351491bf7; authors: Peng Jin, Jiaxu Tian, Dapeng Zhi, Xuejun Wen, Min Zhang
Source: https://doi.org/10.1007/978-3-031-13185-1_10; flags: abstract_prefix_removed;remaining_pdf_hyphen_review; version: not_established_by_this_metadata_audit
Deep Reinforcement Learning (DRL) has demonstrated its strength in developing intelligent systems. These systems shall be formally guaranteed to be trustworthy when applied to safety-critical domains, which is typically achieved by formal verification performed after training. This train-then-verify process has two limits: (i) trained systems are difficult to formally verify due to their continuous and infinite state space and inexplicable AI components ( i.e. , deep neural networks), and (ii) the ex post facto detection of bugs increases both the time- and money-wise cost of training and deployment. In this paper, we propose a novel verification-in-the-loop training framework called Trainify for developing safe DRL systems driven by counterexample-guided abstraction and refinement. Specifically, Trainify trains a DRL system on a finite set of coarsely abstracted but efficiently verifiable state spaces. When verification fails, we refine the abstraction based on returned counterexamples and train again on the finer abstract states. The process is iterated until all predefined properties are verified against the trained system. We demonstrate the effectiveness of our framework on six classic control systems. The experimental results show that our framework yields more reliable DRL systems with provable guarantees without sacrificing system performance such as cumulative reward and robustness than conventional DRL approaches.

## ID 1766 | Label 3 | cav/2021
Causality-Based Game Solving.
Own held-out active rank 173/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/343dd378ee065692a4199dbbffcd7ff0938c9d26; authors: Zoran Popovic
Source: https://doi.org/10.1007/978-3-030-81685-8_42; flags: abstract_prefix_removed;authors_disagree_review; version: not_established_by_this_metadata_audit
We present a causality-based algorithm for solving two-player reachability games represented by logical constraints. These games are a useful formalism to model a wide array of problems arising, e.g., in program synthesis. Our technique for solving these games is based on the notion of subgoals , which are slices of the game that the reachability player necessarily needs to pass through in order to reach the goal. We use Craig interpolation to identify these necessary sets of moves and recursively slice the game along these subgoals. Our approach allows us to infer winning strategies that are structured along the subgoals. If the game is won by the reachability player, this is a strategy that progresses through the subgoals towards the final goal; if the game is won by the safety player, it is a permissive strategy that completely avoids a single subgoal. We evaluate our prototype implementation on a range of different games. On multiple benchmark families, our prototype scales dramatically better than previously available tools.

## ID 1775 | Label 1 | cav/2021
Efficient SMT-Based Analysis of Failure Propagation.
Own held-out active rank 371/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: 10.1007/978-3-030-81688-9_10; authors: Marco Bozzano, Alessandro Cimatti, Anthony Fernandes Pires, Alberto Griggio, Martin Jonáš, Greg Kimberly
Source: https://doi.org/10.1007/978-3-030-81688-9_10; flags: abstract_prefix_removed; version: not_established_by_this_metadata_audit
The process of developing civil aircraft and their related systems includes multiple phases of Preliminary Safety Assessment (PSA). An objective of PSA is to link the classification of failure conditions and effects (produced in the functional hazard analysis phases) to appropriate safety requirements for elements in the aircraft architecture. A complete and correct preliminary safety assessment phase avoids potentially costly revisions to the design late in the design process. Hence, automated ways to support PSA are an important challenge in modern aircraft design. A modern approach to conducting PSAs is via the use of abstract propagation models, that are basically hyper-graphs where arcs model the dependency among components, e.g. how the degradation of one component may lead to the degraded or failed operation of another. Such models are used for computing failure propagations : the fault of a component may have multiple ramifications within the system, causing the malfunction of several interconnected components. A central aspect of this problem is that of identifying the minimal fault combinations, also referred to as minimal cut sets , that cause overall failures. In this paper we propose an expressive framework to model failure propagation, catering for multiple levels of degradation as well as cyclic and nondeterministic dependencies. We define a formal sequential semantics, and present an efficient SMT-based method for the analysis of failure propagation, able to enumerate cut sets that are minimal with respect to the order between levels of degradation. In contrast with the state of the art, the proposed approach is provably more expressive, and dramatically outperforms other systems when a comparison is possible.

## ID 1882 | Label 4 | cav/2020
Formal Analysis and Redesign of a Neural Network-Based Aircraft Taxiing System with VerifAI.
Own held-out active rank 108/284 in outer-1 (not a training prediction in a query's fold).
Original identifier: 10.1007/978-3-030-53288-8_6; authors: Daniel J. Fremont, Johnathan Chiu, Dragos D. Margineantu, Denis Osipychev, Sanjit A. Seshia
Source: https://openalex.org/W3025668533; flags: ; version: not_established_by_this_metadata_audit
We demonstrate a unified approach to rigorous design of safety-critical autonomous systems using the VerifAI toolkit for formal analysis of AI-based systems. VerifAI provides an integrated toolchain for tasks spanning the design process, including modeling, falsification, debugging, and ML component retraining. We evaluate all of these applications in an industrial case study on an experimental autonomous aircraft taxiing system developed by Boeing, which uses a neural network to track the centerline of a runway. We define runway scenarios using the Scenic probabilistic programming language, and use them to drive tests in the X-Plane flight simulator. We first perform falsification, automatically finding environment conditions causing the system to violate its specification by deviating significantly from the centerline (or even leaving the runway entirely). Next, we use counterexample analysis to identify distinct failure cases, and confirm their root causes with specialized testing. Finally, we use the results of falsification and debugging to retrain the network, eliminating several failure cases and improving the overall performance of the closed-loop system.

## ID 1885 | Label 2 | cav/2020
Manthan: A Data-Driven Approach for Boolean Function Synthesis.
Own held-out active rank 185/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: 10.1007/978-3-030-53291-8_31; authors: Priyanka Golia, Subhajit Roy, Kuldeep S. Meel
Source: https://openalex.org/W3024623690; flags: ; version: not_established_by_this_metadata_audit
Boolean functional synthesis is a fundamental problem in computer science with wide-ranging applications and has witnessed a surge of interest resulting in progressively improved techniques over the past decade. Despite intense algorithmic development, a large number of problems remain beyond the reach of the state of the art techniques. Motivated by the progress in machine learning, we propose $$\textsf {Manthan}$$ , a novel data-driven approach to Boolean functional synthesis. $$\textsf {Manthan}$$ views functional synthesis as a classification problem, relying on advances in constrained sampling for data generation, and advances in automated reasoning for a novel proof-guided refinement and provable verification. On an extensive and rigorous evaluation over 609 benchmarks, we demonstrate that $$\textsf {Manthan}$$ significantly improves upon the current state of the art, solving 356 benchmarks in comparison to 280, which is the most solved by a state of the art technique; thereby, we demonstrate an increase of 76 benchmarks over the current state of the art. Furthermore, $$\textsf {Manthan}$$ solves 60 benchmarks that none of the current state of the art techniques could solve. The significant performance improvements, along with our detailed analysis, highlights several interesting avenues of future work at the intersection of machine learning, constrained sampling, and automated reasoning.

## ID 1929 | Label 3 | cav/2020
A Data-Driven Minimal Approach for CAN Bus Reverse Engineering.
Own held-out active rank 228/284 in outer-1 (not a training prediction in a query's fold).
Original identifier: 10.1109/cavs51000.2020.9334650; authors: Alessio Buscemi, German Castignani, Thomas Engel, Ion Turcanu
Source: https://openalex.org/W3087531718; flags: ; version: not_established_by_this_metadata_audit
Current in-vehicle communication systems lack security features, such as encryption and secure authentication. The approach most commonly used by car manufacturers is to achieve security through obscurity - keep the proprietary format used to encode the information secret. However, it is still possible to decode this information via reverse engineering. Existing reverse engineering methods typically require physical access to the vehicle and are time consuming. In this paper, we present a Machine Learning-based method that performs automated Controller Area Network (CAN) bus reverse engineering while requiring minimal time, hardware equipment, and potentially no physical access to the vehicle. Our results demonstrate high accuracy in identifying critical vehicle functions just from analysing raw traces of CAN data.

## ID 2005 | Label 5 | cav/2019
Trust, Resilience and Interpretability of AI Models.
Own held-out active rank 71/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: 10.1007/978-3-030-28423-7_1; authors: Susmit Jha
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 2026 | Label 3 | cav/2019
Polytopic Trees for Verification of Learning-Based Controllers.
Own held-out active rank 180/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: 10.1007/978-3-030-28423-7_8; authors: Sadra Sadraddini, Shen Shen, Osbert Bastani
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 2038 | Label 1 | cav/2019
Subjective Logic-Based Identification of Markov Chains and Its Application to CAV&apos;s Safety.
Own held-out active rank 160/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/89cb0d289eef2d2644adc753b2020c2c6c43e88e; authors: Johannes Muller, Thomas Griebel, Michael Gabb, Michael Buchholz
Source: http://arxiv.org/abs/1911.09950v1; flags: ; version: v1
A reliable estimation of the communication chan-nel which connects automated vehicles is an important steptowards the safety of connected and automated vehicles. The communication channel is usually modeled as Markov chain with slowly time-varying transition rates and is identifiedthrough statistics on the observed state transitions. However, the classical identification approach lacks a measure on how reliable the identification results, and thus the channel, are. In this work, we propose an identification method, based onthe subjective logic theory, which features such a reliability measure in terms of statistical uncertainty. We demonstrate through simulations that the proposed method is capable of quickly responding to parameter changes. Furthermore, it is shown that the transition rates of the Markov chain are tracked with high accuracy. Finally, we validate our results by a real-world experiment.

## ID 2088 | Label 3 | cav/2018
Continuous Formal Verification of Amazon s2n.
Own held-out active rank 310/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: 10.1007/978-3-319-96142-2_26; authors: Andrey Chudnov, Nathan Collins, Byron Cook, Joey Dodds, Brian Huffman, Colm MacCárthaigh, Stephen Magill, Eric Mertens, Eric Mullen, Serdar Tasiran, Aaron Tomb, Eddy Westbrook
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 2175 | Label 4 | cav/2017
DryVR: Data-Driven Verification and Compositional Reasoning for Automotive Systems.
Own held-out active rank 327/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: 10.1007/978-3-319-63387-9_22; authors: Chuchu Fan, Bolun Qi, Sayan Mitra, Mahesh Viswanathan
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 2236 | Label 1 | cav/2016
Termination Analysis of Probabilistic Programs Through Positivstellensatz&apos;s.
Own held-out active rank 143/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/4a0db03cd946afccd3834cd01dca6350bb5afe16; authors: Marcel Moosbrugger
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 2257 | Label 4 | cav/2016
Model Checking at Scale: Automated Air Traffic Control Design Space Exploration.
Own held-out active rank 141/284 in outer-0 (not a training prediction in a query's fold).
Original identifier: 10.1007/978-3-319-41540-6_1; authors: Marco Gario, Alessandro Cimatti, Cristian Mattarei, Stefano Tonetta, Kristin Yvonne Rozier
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 2283 | Label 1 | cav/2016
Progressive Reasoning over Recursively-Defined Strings.
Own held-out active rank 138/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: 10.1007/978-3-319-41528-4_12; authors: Minh-Thai Trinh, Duc-Hiep Chu, Joxan Jaffar
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 2317 | Label 3 | lics/2025
Probabilistic Strategies: Definability and the Tensor Completeness Problem.
Own held-out active rank 253/284 in outer-1 (not a training prediction in a query's fold).
Original identifier: 10.1109/lics65433.2025.00043; authors: Nathan Bowler, Sergey Goncharov, Paul Blain Levy
Source: https://openalex.org/W4415003872; flags: ; version: not_established_by_this_metadata_audit
Programs that combine I/O and countable probabilistic choice, modulo either bisimilarity or trace equivalence, can be seen as describing a probabilistic strategy. For well-founded programs, we might expect to axiomatize bisimilarity via a sum of equational theories and trace equivalence via a tensor of such theories. This is by analogy with similar results for nondeterminism, established previously. While bisimilarity is indeed axiomatized via a sum of theories, and the tensor is indeed at least sound for trace equivalence, completeness in general, remains an open problem. Nevertheless, we show completeness in the case that either the probabilistic choice or the I/O operations used are finitary. We also show completeness up to impersonation, i.e. that the tensor theory regards trace equivalent programs as solving the same system of equations. This entails completeness up to the cancellation law of the probabilistic choice operator.Furthermore, we show that a probabilistic trace strategy arises as the semantics of a well-founded program iff it is victorious. This means that, when the strategy is played against any partial counterstrategy, the probability of play continuing forever is zero.We link our results (and open problem) to particular monads that can be used to model computational effects.

## ID 2369 | Label 5 | lics/2024
Separating Markov&apos;s Principles.
Own held-out active rank 282/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/a328d89da1e92e1f5f9d36b7ee01003ba6ec677d; authors: Mordecai Waegell, Jeff Tollaksen, Yakir Aharonov
Source: https://lics.siglog.org/lics24/toc.html; flags: ; version: not_established_by_this_metadata_audit
Markov's principle (MP) is an axiom in some varieties of constructive mathematics, stating that Σ 0 1 propositions (i.e. existential quantification over a decidable predicate on N) are stable under double negation. However, there are various non-equivalent definitions of decidable predicates and thus Σ 0 1 in constructive foundations, leading to non-equivalent Markov's principles. While this fact is well-reported in the literature, it is often overlooked, leading to wrong claims in standard references and published papers. In this paper, we clarify the status of three natural variants of MP in constructive mathematics, by giving respective equivalence proofs to different formulations of Post's theorem, to stability of termination of computations, to completeness of various proof systems w.r.t. some model-theoretic semantics for Σ 0 1 -theories, and to finiteness principles for both extended natural numbers and trees. The first definition (MP P ) uses a purely propositional definition of Σ 0 1 for predicates on natural numbers N, while the second one (MP B ) relies on functions N → B, and the third one (MP PR ) on a subset of these functions expressible in an explicit model of computation. We then prove that MP P is strictly stronger than MP B , and that MP B is strictly stronger than MP PR for variants of Martin-Löf's constructive type theory (MLTT), leading to separation results for the above theorems. These separations are achieved through a model construction of MLTT in [EQUATION], a type theory parameterised by effects, which can be syntactically restricted as needed. We replicate effectful techniques going back to Kreisel twice to refute different logical principles (first MP B , then MP P ), while simultaneously satisfying variants of those principles (first MP PR , then MP B ) when effects are restricted. All our results are checked by a proof assistant.

## ID 2383 | Label 5 | lics/2024
Soundness of reset workflow nets.
Own held-out active rank 312/284 in outer-1 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/24dd5d814dd7e3e9471154fb677e2da57dd31e57; authors: Julio B. Clempner
Source: https://lics.siglog.org/lics24/toc.html; flags: ; version: not_established_by_this_metadata_audit
Workflow nets are a well-established variant of Petri nets for the modeling of process activities such as business processes. The standard correctness notion of workflow nets is soundness, which comes in several variants. Their decidability was shown decades ago, but their complexity was only identified recently. In this work, we are primarily interested in two popular variants: 1-soundness and generalised soundness. Workflow nets have been extended with resets to model workflows that can, e.g., cancel actions. It has been known for a while that, for this extension, all variants of soundness, except possibly generalised soundness, are undecidable. We complete the picture by showing that generalised soundness is also undecidable for reset workflow nets. We then blur this undecidability landscape by identifying a property, coined "1-in-between soundness", which lies between 1-soundness and generalised soundness. It reveals an unusual non-monotonic complexity behaviour: a decidable soundness property is in between two undecidable ones. This can be valuable in the algorithmic analysis of reset workflow nets, as our procedure yields an output of the form "1-sound" or "not generalised sound" which is always correct.

## ID 2434 | Label 5 | lics/2024
A Completeness Theorem for Probabilistic Regular Expressions.
Own held-out active rank 80/284 in outer-0 (not a training prediction in a query's fold).
Original identifier: 10.1145/3661814.3662084; authors: Wojciech Różowski, Alexandra Silva
Source: https://openalex.org/W4399889406; flags: ; version: not_established_by_this_metadata_audit
We introduce Probabilistic Regular Expressions (PRE), a probabilistic analogue of regular expressions denoting probabilistic languages in which every word is assigned a probability of being generated. We present and prove the completeness of an inference system for reasoning about probabilistic language equivalence of PRE based on Salomaa's axiomatisation of Kleene Algebra.

## ID 2439 | Label 1 | lics/2024
Complete Game Logic with Sabotage.
Own held-out active rank 292/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: 10.1145/3661814.3662121; authors: Noah Abou El Wafa, André Platzer
Source: https://openalex.org/W4394868170; flags: ; version: not_established_by_this_metadata_audit
Game logic with sabotage (GLs) is introduced as a simple and natural extension of Parikh's game logic with a single additional primitive, which allows players to lay traps for the opponent. GLs can be used to model infinite sabotage games, in which players can change the rules during game play. In contrast to game logic, which is strictly less expressive, GLs is exactly as expressive as the modal μ-calculus. This reveals a close connection between the entangled nested recursion inherent in modal fixpoint logics and adversarial dynamic rule changes characteristic for sabotage games. A natural Hilbert-style proof calculus for GLs is presented and proved complete using syntactic equiexpressiveness reductions. The completeness of a simple extension of Parikh's calculus for game logic follows.

## ID 2456 | Label 4 | lics/2023
Folding interpretations.
Own held-out active rank 155/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: 10.1109/lics56636.2023.10175796; authors: Mikołaj Bojańczyk
Source: https://openalex.org/W4384302143; flags: ; version: not_established_by_this_metadata_audit
We study the polyregular string-to-string functions, which are certain functions of polynomial output size that can be described using automata and logic. We describe a system of combinators that generates exactly these functions. Unlike previous systems, the present system includes an iteration mechanism, namely fold. Although unrestricted fold can define all primitive recursive functions, we identify a type system (inspired by linear logic) that restricts fold so that it defines exactly the polyregular functions. We also present related systems, for quantifier-free functions as well as for linear regular functions on both strings and trees.

## ID 2548 | Label 2 | lics/2022
Milner&apos;s Proof System for Regular Expressions Modulo Bisimilarity is Complete: Crystallization: Near-Collapsing Process Graph Interpretations of Regular Expressions.
Own held-out active rank 298/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/01e75c2e98e29bae2cbddade2509246e0f9b2565; authors: Clemens Armin Grabmayer
Source: https://lics.siglog.org/lics22/toc.html; flags: ; version: not_established_by_this_metadata_audit
Milner (1984) defined a process semantics for regular expressions. He formulated a sound proof system for bisimilarity of process interpretations of regular expressions, and asked whether this system is complete. We report conceptually on a proof that shows that Milner’s system is complete, by motivating and describing all of its main steps. We substantially refine the completeness proof by Grabmayer and Fokkink (2020) for the restriction of Milner’s system to ‘1-free’ regular expressions. As a crucial complication we recognize that process graphs with empty-step transitions that satisfy the layered loop-existence/elimination property LLEE are not closed under bisimulation collapse (unlike process graphs with LLEE that only have proper-step transitions). We circumnavigate this obstacle by defining a LLEE-preserving ‘crystallization procedure’ for such process graphs. By that we obtain ‘near-collapsed’ process graphs with LLEE whose strongly connected components are either collapsed or of ‘twin-crystal’ shape. Such near-collapsed process graphs guarantee provable solutions for bisimulation collapses of process interpretations of regular expressions.

## ID 2558 | Label 3 | lics/2022
Probabilistic Verification Beyond Context-Freeness.
Own held-out active rank 209/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: 10.1145/3531130.3533351; authors: Guanyan Li, Andrzej Murawski, Luke Ong
Source: https://openalex.org/W4289800026; flags: ; version: not_established_by_this_metadata_audit
Probabilistic pushdown automata (recursive state machines) are a widely known model of probabilistic computation associated with many decidable problems concerning termination (time) and linear-time model checking. Higher-order recursion schemes (HORS) are a prominent formalism for the analysis of higher-order computation.

## ID 2568 | Label 2 | lics/2022
Smooth approximations and CSPs over finitely bounded homogeneous structures.
Own held-out active rank 355/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: 10.1145/3531130.3533353; authors: Antoine Mottet, Michael Pinsker
Source: https://openalex.org/W3105175762; flags: ; version: not_established_by_this_metadata_audit
We introduce the novel machinery of smooth approximations, and apply it to confirm the CSP dichotomy conjecture for first-order reducts of the random tournament, and to give new short proofs of the conjecture for various homogeneous graphs including the random graph (STOC’11, ICALP’16), and for expansions of the order of the rationals (STOC’08). Apart from obtaining these dichotomy results, we show how our new proof technique allows to unify and significantly simplify the previous results from the literature. For all but the last structure, we moreover characterize for the first time those CSPs which are solvable by local consistency methods, again using the same machinery.

## ID 2581 | Label 1 | lics/2021
Comonadic semantics for guarded fragments.
Own held-out active rank 389/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: 10.1109/lics52264.2021.9470594; authors: Samson Abramsky, Dan Marsden
Source: https://openalex.org/W3173471069; flags: ; version: not_established_by_this_metadata_audit
In previous work ([1], [2], [3]), it has been shown how a range of model comparison games which play a central role in finite model theory, including Ehrenfeucht-Fraïssé, pebbling, and bisimulation games, can be captured in terms of resource-indexed comonads on the category of relational structures. Moreover, the coalgebras for these comonads capture important combinatorial parameters such as tree-width and tree-depth.The present paper extends this analysis to quantifier-guarded fragments of first-order logic. We give a systematic account, covering atomic, loose and clique guards. In each case, we show that coKleisli morphisms capture winning strategies for Duplicator in the existential guarded bisimulation game, while back-and-forth bisimulation, and hence equivalence in the full guarded fragment, is captured by spans of open morphisms. We study the coalgebras for these comonads, and show that they correspond to guarded tree decompositions. We relate these constructions to a syntax-free setting, with a comonad on the category of hypergraphs.

## ID 2588 | Label 4 | lics/2021
Categories of Nets.
Own held-out active rank 204/284 in outer-4 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/ee32185dbda2f596c37cdb051fea34ab144812c9; authors: Ross Duncan
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 2598 | Label 3 | lics/2021
On Logics and Homomorphism Closure.
Own held-out active rank 109/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: 10.1109/lics52264.2021.9470511; authors: Manuel Bodirsky, Thomas Feller, Simon Knauer, Sebastian Rudolph
Source: https://openalex.org/W3159609930; flags: remaining_pdf_hyphen_review; version: not_established_by_this_metadata_audit
Predicate logic is the premier choice for specifying classes of relational structures. Homomorphisms are key to describing correspondences between relational structures. Questions concerning the interdependencies between these two means of characterizing (classes of) structures are of fundamental interest and can be highly non-trivial to answer. We investigate several problems regarding the homomorphism closure (homclosure) of the class of all (finite or arbitrary) models of logical sentences: membership of structures in a sentence's homclosure; sentence homclosedness; homclosure characterizability in a logic; normal forms for homclosed sentences in certain logics. For a wide variety of fragments of first- and second-order predicate logic, we clarify these problems' computational properties.

## ID 2602 | Label 5 | lics/2021
A Logic for Locally Complete Abstract Interpretations.
Own held-out active rank 207/284 in outer-1 (not a training prediction in a query's fold).
Original identifier: 10.1109/lics52264.2021.9470608; authors: Roberto Bruni, Roberto Giacobazzi, Roberta Gori, Francesco Ranzato
Source: https://openalex.org/W3175673396; flags: remaining_pdf_hyphen_review; version: not_established_by_this_metadata_audit
We introduce the notion of local completeness in abstract interpretation and define a logic for proving both the correctness and incorrectness of some program specification. Abstract interpretation is extensively used to design sound-by-construction program analyses that over-approximate program behaviours. Completeness of an abstract interpretation A for all possible programs and inputs would be an ideal situation for verifying correctness specifications, because the analysis can be done compositionally and no false alert will arise. Our first result shows that the class of programs whose abstract analysis on A is complete for all inputs has a severely limited expressiveness. A novel notion of local completeness weakens the above requirements by considering only some specific, rather than all, program inputs and thus finds wider applicability. In fact, our main contribution is the design of a proof system, parameterized by an abstraction A, that, for the first time, combines over- and under-approximations of program behaviours. Thanks to local completeness, in a provable triple ⊢A [P ] c [Q], the assertion Q is an under-approximation of the strongest post-condition post[c](P ) such that the abstractions in A of Q and post[c](P ) coincide. This means that Q is never too coarse, namely, under mild assumptions, the abstract interpretation of c does not yield false alerts for the input P iff Q has no alert. Thus, ⊢ A [P ] c [Q] not only ensures that all the alerts raised in Q are true ones, but also that if Q does not raise alerts then c is correct.

## ID 2645 | Label 1 | lics/2021
Perspective Multi-Player Games.
Own held-out active rank 270/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: 10.1109/lics52264.2021.9470616; authors: Orna Kupferman, Noam Shenwald
Source: https://openalex.org/W3174868852; flags: ; version: not_established_by_this_metadata_audit
Perspective games model multi-agent systems in which agents can view only the parts of the system that they own. Unlike the observation-based model of partial visibility, where uncertainty is longitudinal – agents partially observe the full history, uncertainty in perspective games is transverse – agents fully observe parts of the history. So far, researchers studied zero-sum two-player perspective games. There, the objective of one agent (the system) is to satisfy a given specification, and the objective of the second agent (the environment) is to fail the specification.We study richer and more realistic settings of perspective games. We consider games with more than two players, and distinguish between zero-sum games, where the objectives of the players form a partition of all possible behaviors, zero-sum games among coalitions, where agents in a coalition share their objectives but do not share their visibility, and non-zero-sum games, where each agent has her own objectives and is assumed to be rational rather than hostile. In the non-zero-sum setting, we are interested in stable outcomes of the game; in particular, Nash equilibria.We show that, as is the case with longitudinal uncertainty, transverse uncertainty leads to undecidability in settings with three or more players that include coalitions or non-zero-sum objectives. We then focus on two-player non-zero-sum perspective games. There, finding and reasoning about stable outcomes is decidable, and in fact, unlike the case with longitudinal uncertainty, can be done in the same complexity as in games with full visibility. In particular, we study rational synthesis in the perspective setting, where the goal is to generate systems that satisfy their specification when interacting with rational environments. Our study includes Boolean objectives given by automata or LTL formulas, as well as a multi-valued setting, where the objectives are ${\text{LTL}}\left[ {\mathcal{F}} \right]$ formulas with satisfaction values in [0, 1], and the agents aim to maximize the satisfaction value of their objectives.

## ID 2745 | Label 3 | lics/2019
Matching μ-Logic.
Own held-out active rank 189/284 in outer-1 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/c1a59bf09f6f70187aa3e574beb3b9719304cca6; authors: Patrick Noll
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 2832 | Label 2 | lics/2018
Sound up-to techniques and Complete abstract domains.
Own held-out active rank 262/284 in outer-3 (not a training prediction in a query's fold).
Original identifier: 10.1145/3209108.3209169; authors: Filippo Bonchi, Pierre Ganty, Roberto Giacobazzi, Dusko Pavlovic
Source: https://openalex.org/W2799247498; flags: ; version: not_established_by_this_metadata_audit
Abstract interpretation is a method to automatically find invariants of programs or pieces of code whose semantics is given via least fixed-points. Up-to techniques have been introduced as enhancements of coinduction, an abstract principle to prove properties expressed via greatest fixed-points.

## ID 2861 | Label 3 | lics/2018
Classical realizability as a classifier for nondeterminism.
Own held-out active rank 234/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: 10.1145/3209108.3209140; authors: Guillaume Geoffroy
Source: https://openalex.org/W2798724293; flags: ; version: not_established_by_this_metadata_audit
We show how the language of Krivine's classical realizability may be used to specify various forms of nondeterminism and relate them with properties of realizability models. More specifically, we introduce an abstract notion of multi-evaluation relation which allows us to finely describe various nondeterministic behaviours. This defines a hierarchy of computational models, ordered by their degree of nondeterminism, similar to Sazonov's degrees of parallelism. What we show is a duality between the structure of the characteristic Boolean algebra of a realizability model and the degree of nondeterminism in its underlying computational model.

## ID 2921 | Label 3 | lics/2017
Strategy logic with imperfect information.
Own held-out active rank 156/284 in outer-0 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/527ca1d9d834437843e075281ccf3486e1fc8a08; authors: 
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]

## ID 3071 | Label 1 | lics/2016
The Complexity of Coverability in ν-Petri Nets.
Own held-out active rank 249/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/43bb58659605d93f7463a109c486d3f91bf036cb; authors: 
Source: https://inria.hal.science/hal-01265302v2; flags: ; version: not_established_by_this_metadata_audit
We show that the coverability problem in ν-Petri nets is complete for 'double Ackermann' time, thus closing an open complexity gap between an Ackermann lower bound and a hyper-Ackermann upper bound. The coverability problem captures the verification of safety properties in this nominal extension of Petri nets with name management and fresh name creation. Our completeness result establishes ν-Petri nets as a model of intermediate power among the formalisms of nets enriched with data, and relies on new algorithmic insights brought by the use of well-quasi-order ideals.

## ID 3075 | Label 3 | lics/2016
Quantitative Algebraic Reasoning.
Own held-out active rank 96/285 in outer-2 (not a training prediction in a query's fold).
Original identifier: https://www.semanticscholar.org/paper/66e4eae69f9728e286f7182c69265ccb3d6db96b; authors: John P. Jack, Patrick W. Thompson
Source: ; flags: ; version: not_established_by_this_metadata_audit
[MISSING ABSTRACT]
