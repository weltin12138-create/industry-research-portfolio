# Commercializing Embodied AI Models, Training Data, and Software Platforms

Weltin Shao　｜　Data as of December 2026

Keywords: Embodied AI, Robot foundation models, Vision-language-action models, Training data, Simulation-based validation, Industrial software

[中文](README.md) · [Download PDF](../../output/embodied-ai-model-data-software-report-en.pdf) · [Main model workbook](../../output/embodied_ai_model_data_software_evidence.xlsx) · [Supplemental calculations (S1; S2 sheets)](../../output/Weltin-Embodied-R2-supplementary-calculations.xlsx)

## 01　The industrial value of embodied AI software

Industrial robots have traditionally been developed around specific workpieces, equipment and production environments. Advances in machine vision, language models and robotic control are allowing individual models to understand instructions, identify objects and generate actions. In 2026, AgiBot published experimental results for the same world-action model on two robots at different training-data scales. Google DeepMind used separate embodied reasoning and action models in a proof of concept for automotive parts kitting at Mercedes-Benz factories. On the commercial side, Physical Intelligence began offering hosted fine-tuning and inference to robot developers in October. These developments broaden the industry's focus beyond the performance of an individual robot to whether its capabilities can become software and services that can be reused across tasks and customers. [\[1\]](#user-content-ref-1)[\[3\]](#user-content-ref-3)[\[15\]](#user-content-ref-15)

Vision-language-action (VLA) models generally turn observations, such as camera inputs, and task instructions into robot actions. World-action models (WAMs) also predict changes in the environment to help generate actions. The two approaches can use different training methods and can work alongside conventional control, vision and planning modules. Factories still need to specify workpiece acceptance standards, the operating range of mechanical systems, safety limits during execution and procedures for handling exceptions. Assessing the commercial opportunities for software companies therefore requires distinguishing four activities: model development, obtaining usable training data, on-site integration and long-term operational services.

**Exhibit 01    How embodied AI software creates value｜Analytical framework**

| Activity | Main products or services | Outcomes for customers to verify |
| --- | --- | --- |
| Data and training infrastructure | Collection, labeling, data governance, computing resources and simulation environments | Task coverage, acceptance records and cost per usable sample |
| Foundation models and adaptation | Task reasoning, action generation, fine-tuning and model evaluation | Completion of target tasks on specified equipment and in unseen environments |
| Industrial applications and systems integration | Workstation interfaces, production systems, workflow configuration and exception handling | Engineering hours for initial launch, line modifications, on-site quality and safety |
| Operations and ongoing services | Inference, version upgrades, data feedback, monitoring and maintenance | Actual service usage, human intervention, continuous availability and renewals |

Source: Author’s analytical framework based on the cases in this report (Exhibit 01).

A single company may provide all four services, or several suppliers may deliver them together. Foundation models can reduce the work of learning action representations from scratch. However, equipment, product batches and production requirements still vary by factory. Better model-training efficiency can therefore result in measurable procurement benefits when it is accompanied by reductions in the time and cost of equipment adaptation and on-site validation. Using public experiments and business disclosures, this report examines model generalization, data acquisition and validation, software pricing, and the cost of reuse across sites.

## 02　Model capabilities and empirical validation

### Training-data scale and task success in a common experiment

In the GE-Act 2.0 technical report, AgiBot studies how training-data scale affects robotic manipulation. Starting from the same pretrained components and training recipe, the researchers use nested data pools of 300, 1,200, 5,000 and 30,000 hours for subsequent joint training. Each smaller pool is contained within the larger pools. Each run trains until one pass through the data or its permitted computing time is reached, whichever occurs first. The researchers evaluate the resulting models on two robots, G1-OP and G2-90D. At each scale, the evaluation covers 100 manipulation tasks in 20 skill groups, with 10 trials per task on each robot. Testing uses unseen object instances, scenes, backgrounds and lighting conditions, without additional fine-tuning for the evaluation task or robot embodiment. [\[1\]](#user-content-ref-1)

**Exhibit 02    Task success rates at larger joint-training data scales｜GE-Act 2.0 research experiment; Units: hours, %**

![GE-Act 2.0 task success on the same task set at four joint-training data scales](assets/model-scaling.en.svg)

Sources: [\[1\]](#user-content-ref-1). Version 3, October 24, 2026, section 5.2.1, figures 8–9 and appendix C, table 8.

As the subsequent joint-training data grows from 300 to 30,000 hours, G1-OP's average task success rate rises from 17.1% to 44.1%, an increase of 27.0 percentage points. G2-90D's success rate rises from 13.4% to 31.1%, an increase of 17.7 percentage points. The researchers report that trajectories from G2-90D account for less than 2% of the joint-training data. Its improvement suggests that expanding the shared data pool across embodiments may benefit robots for which less data is available. All four data scales form part of a broader training-scale experiment using the same training recipe. The results reflect that overall scaling approach. Companies can build on this evidence to evaluate the potential for sharing data and models across robot types. [\[1\]](#user-content-ref-1)

Even at 30,000 hours of joint-training data, more than half of the trials on each robot remain unsuccessful. Unlike long-term acceptance testing for a particular workpiece at a fixed site, the experiment measures the model's ability to learn from data and adapt to a broad range of new tasks and objects. Commercial applications require companies to identify tasks with sustained demand, collect additional on-site data, improve execution and verify long-term quality.

The four data scales above refer to joint training. The model's visual-prediction component was pretrained on 39,000 hours of instruction and video data, while its action-inference component was pretrained on 32,000 hours of action-labeled trajectories. These two datasets differ in type and purpose, and some data may also be reused in joint training. Accounting for the full cost of model development requires tracking the actual data, computing resources and engineering effort for each pretraining stage separately. [\[1\]](#user-content-ref-1)

### From individual actions to sequential tasks

When executing a sequential task, a robot may need to recognize the relevant objects, follow a sequence and replan in response to the results of earlier actions. In December 2026, Physical Intelligence released π1 and compared different model versions using more than 300 task instructions in unseen environments. The researchers conducted over 10,000 evaluation trials totaling approximately 600 hours, covering evaluations of several versions.

**Exhibit 03    Another way to measure sequential task capability｜Physical Intelligence research experiment; Units: seconds, minutes**

| Model version | Expert operation time at 50% task progress | Implication for evaluation |
| --- | ---: | --- |
| π0.5 | 8 seconds | Short manipulation skills underpin validation of longer tasks |
| π0.7 | 39 seconds | The ability to handle more successive manipulation steps |
| π1 | Nearly 7 minutes | More complex sequential manipulation in the reported evaluation tasks |

Sources: [\[2\]](#user-content-ref-2). The researchers fit the relationship between task progress and the time an expert needs to complete a task by remotely operating the same robot. They estimate the task horizon at the point corresponding to 50% of steps completed.

Using the time an expert needs to complete a task by remotely operating the same robot as a measure of task complexity, π1 reaches 50% step progress on the researchers' fitted curve at a task horizon of nearly 7 minutes. This provides a way to track multistep capabilities across model versions. For factories, successfully completing longer tasks could reduce the need for human restarts and instruction setup between operations. Actual benefits should be measured through accepted workstation output and the time required to resolve failures.

**Exhibit 04    Models, robots and factory workflows each require validation｜Public development and field cases; Units: tasks, %, hours**

| Evidence | Disclosed capabilities or progress | Implication for factory deployment |
| --- | --- | --- |
| Gemini Robotics 2.5 | Researchers evaluated more than 200 distinct tasks; Apollo 2 achieved a 96% task success rate in an automotive parts kitting proof of concept at Mercedes-Benz sites in Hungary and Germany | Record sample size, cycle time and human intervention in the actual process to assess service consistency |
| Unitree UnifoLM-WLA-1.0 | Base model weights and fine-tuning code released in September 2026; company reports training on approximately 2,500 hours of real-robot data and a single model covering 64 tasks | Allows developers to explore reuse across tasks and grippers; deployment still requires individual task acceptance |
| NVIDIA GR00T N1.7 | Provides an open VLA model adaptable to different robots and tasks, along with data, simulation and training tools | Companies may choose a common development framework and must validate the target robot's interfaces and manipulation |

Sources: [\[3\]](#user-content-ref-3)[\[4\]](#user-content-ref-4)[\[7\]](#user-content-ref-7). These cases use their own models, tasks and reporting definitions.

The Mercedes-Benz project uses high-level embodied reasoning to track workflow progress and an action model to control actuators, including the robotic arms. It takes automotive metal brackets from bins and places them into containers in a specified sequence. Google DeepMind reports a 96% success rate for this proof of concept. Its public materials do not provide trial counts, results broken down by factory, accepted output per shift or maintenance time. Customers adopting a similar layered approach should separately verify workflow instruction comprehension, action execution success and the stability of the actual control system. Companies may also retain components that have already passed acceptance testing when replacing another model component, reducing repeat testing.

Compared with training a control model for a single robot configuration, Unitree reports that UnifoLM-WLA-1.0 supports different grippers and a range of manipulation tasks. The open-source releases provide development tools and weights that can be used for further validation. Developers still need to map action spaces, integrate sensors and equipment interfaces, acquire task-specific data and complete on-site acceptance. A model's increasing task coverage reduces engineering costs for new projects when these deployment activities can also be reused.

## 03　The composition and procurement of training data

Robot-training data can include ordinary images and text, as well as sequential video, robot joint states, action commands and the outcome of each task. Images and text help models understand objects and environments. Real-robot data with action records can also teach a model how the robot interacts with its surroundings during manipulation. Simulation can generate additional scenarios and action records without occupying all physical workstations. Companies should determine which data they need based on training objectives and apply quality standards appropriate to each data type.

**Exhibit 05    Public data resources and their uses｜Project and company disclosures; Units: trajectories, hours, categories, tasks, robots**

| Dataset or model | Disclosed data composition | Units and scope |
| --- | --- | --- |
| Open X-Embodiment | 21 institutions collected over 1 million real-robot trajectories across 22 robot embodiments, demonstrating 527 skills | Trajectories are recorded sequences and skills are data categories; factory operating time requires separate records |
| AgiBot World Beta | Over 1 million trajectories from 100 robots, totaling 2,976.4 hours, covering more than 200 tasks and 87 atomic skills | Data duration for this release; model-training stages use separately disclosed data |
| NVIDIA GR00T N1.7 | Approximately 32,000 hours of real demonstrations and human egocentric video, plus approximately 8,000 hours of simulated rollouts and demonstrations | Real and simulated data are measured separately; real demonstrations include human video |
| GE-Act 2.0 | 39,000, 32,000 and 30,000 hours of data for visual prediction, action inference and joint training, respectively | Stage-specific data durations, potentially overlapping, rather than a unique total of real-robot collection hours |

Sources: [\[5\]](#user-content-ref-5)[\[6\]](#user-content-ref-6)[\[7\]](#user-content-ref-7)[\[1\]](#user-content-ref-1). Data projects differ in version, tasks and recording format.

Open X-Embodiment shows how robot data from different research institutions and devices can be collected in a standardized format. AgiBot World Beta offers a specific data resource covering a range of manipulation tasks. For companies, consistently recording video, robot states and actions allows existing trajectories to enter common training workflows. LeRobot's public tools use synchronized video, state and action records, helping developers capture and process data from different devices. [\[8\]](#user-content-ref-8) For data suppliers, deliverables extend beyond the raw files to format conversion, quality screening, task annotation and the maintenance of provenance records.

### Data services with actual payment records

Procurement notices and accepted customer projects offer stronger evidence of spending decisions than planned data volumes. Contracts between data suppliers and customers may be priced by project, accepted record or project milestone. Training infrastructure may also be priced according to the contracted service term.

**Exhibit 06    Procurement demand for data engineering and training platforms｜Company and customer announcements; Units: hours, RMB 10,000**

| Procurement or service case | Disclosed delivery or winning bid | Business stage |
| --- | --- | --- |
| Nexscient / Flipside AI | Collected and annotated over 28,000 hours of egocentric video of household activities for a US robotics AI customer in January–August 2026; the company says the customer accepted and paid for all of it | Progressed from a small paid pilot to a delivered and paid project |
| International Digital Economy Academy (IDEA): embodied AI data-collection technical services | Winning bid of 294.624 (RMB 10,000) announced on July 31, 2026, with a one-year service term | Supplier selected; performance follows the contract |
| Same customer: Futian Laboratory embodied AI model-training platform rental | Winning bid of approximately 2,847.28 (RMB 10,000) announced on July 23, 2026, with an initial one-year service term | Training-platform rental; renewal depends on the customer's assessment of performance |

Sources: [\[9\]](#user-content-ref-9)[\[11\]](#user-content-ref-11)[\[12\]](#user-content-ref-12). The two bids concern different services and contract terms; public notices do not specify delivery quantities suitable for deriving a comparable unit price.

Flipside AI delivered egocentric video of actual household activities and related annotations. These records help models learn how people interact with objects. They differ from recordings of robots responding to instructions and executing physical actions. The published figures establish the delivery scale and the payment status disclosed by the company; the contract value for this customer was not disclosed.

Nexscient reported data-engineering and content-service revenue of US$1,164,761 for the third quarter of 2026 and consolidated revenue of US$2,274,873 for the first nine months. Flipside AI was consolidated beginning April 1, so the latter figure covers the post-acquisition period in the consolidated accounts. These services cover several business customers. The company's revenue recognition policy recognizes revenue as services are rendered, with payment generally due 30–60 days after invoicing. [\[10\]](#user-content-ref-10) Assessing the company should focus on delivered and paid projects, follow-on orders from independent customers and project-specific costs. Consolidated revenue does not cover the same customers, period or business scope as the single 28,000-hour delivery.

The Chinese procurement cases similarly show that data collection and training platforms can generate separate orders. The platform-rental service may be renewed up to twice after its initial one-year term, depending on contract performance. Completed acceptance and actual renewal would provide more meaningful evidence of sustained demand than the winning bid alone.

## 04　The economics of data collection and simulation-based validation

Collecting robot demonstrations at physical workstations involves equipment, operators, resets, quality review and labeling. Simulation requires environments that match the actual workstation, generation rules and screening of the resulting records. Simulation can broaden the training scenarios, but differences in robot dynamics, contact friction, fixtures and visual conditions can change model performance on physical equipment. Data-cost estimates should therefore retain independent real-world test sets and on-site validation costs.

### A cost comparison for the same training objective

Suppose a company needs 6,000 records meeting its internal screening requirements for one type of manipulation task. The first training recipe uses entirely real-robot data. The second replaces half of the records with simulated data, as a candidate recipe for further evaluation. Real and simulated records may contribute differently to model learning. The extent to which reduced real-robot collection can deliver equivalent model performance is established through physical workstation testing after training. All collection, labeling and validation costs are illustrative assumptions.

**Exhibit 07    Converting scheduled collection time into accepted real training trajectories｜Illustrative scenario; Units: attempts, trajectories, minutes, hours, %**

| Metric | All-real collection | Real portion of mixed recipe |
| --- | ---: | ---: |
| Target accepted real training trajectories | 6,000 | 3,000 |
| Share of real attempts passing quality screening | 80% | 80% |
| Required attempts | 7,500 | 3,750 |
| Manipulation and reset time per attempt | 3 | 3 |
| Recorded video duration per attempt | 2 | 2 |
| Share of scheduled time used for productive collection | 75% | 75% |
| Scheduled real-data collection hours | 500 | 250 |
| Raw real video hours | 250 | 125 |
| Accepted real video hours after screening | 200 | 100 |

Source: Author’s scenario for Exhibit 07. See the accompanying workbook for inputs and calculations.

Under the all-real recipe, obtaining 6,000 accepted trajectories requires 7,500 attempts. Each attempt takes 3 minutes, including reset time, and 75% of scheduled time is used for these attempts. Scheduled collection time is therefore 7,500 × 3 ÷ 60 ÷ 75% = 500 hours. Real video retained after screening accounts for 200 hours; the remaining time includes resets, unsuccessful attempts and waiting. Actual data costs depend on the total collection resources, not merely the duration of the saved video. This example selects trajectories meeting the requirements for training demonstrations of a specific task. For models learning to handle exceptions or recover actions, companies can also preserve useful failure records rather than discard every unsuccessful attempt.

**Exhibit 08    Simulation reduces collection volumes but physical testing remains necessary｜Illustrative scenario; Units: RMB 10,000, records**

| Cost or quantity | All-real recipe | Mixed recipe | Mixed recipe with extra real validation |
| --- | ---: | ---: | ---: |
| Accepted real trajectories / simulated records | 6,000 / 0 | 3,000 / 3,000 | 3,000 / 3,000 |
| Real collection: RMB 240 per scheduled hour | 12.000 | 6.000 | 6.000 |
| Real labeling and screening: RMB 4 per attempt | 3.000 | 1.500 | 1.500 |
| Simulation generation and screening: RMB 3 per raw record | 0 | 1.125 | 1.125 |
| Simulation environment setup and calibration | 0 | 4.000 | 4.000 |
| Data governance and storage | 1.000 | 1.000 | 1.000 |
| Independent physical workstation validation | 1.000 | 1.000 | 1.000 |
| Additional on-site validation | 0 | 0 | 3.000 |
| Total | 17.000 | 14.625 | 17.625 |

Source: Author’s scenario for Exhibit 08. See the accompanying workbook for inputs and calculations.

For the 3,000 simulated records in the mixed recipe, an 80% screening pass rate requires 3,750 raw records at a cost of RMB 11,250. Establishing and calibrating the simulation environment costs another RMB 40,000. The total collection, simulation and independent validation costs for the two initial recipes are RMB 170,000 and RMB 146,250, respectively. If both recipes yield models that meet the same physical workstation quality and safety requirements after training, the mixed recipe saves RMB 23,750. If additional on-site validation costing RMB 30,000 is required, the total increases to RMB 176,250, exceeding the all-real recipe.

Each type of record is measured according to its own generation and screening process, and the same physical workstation tests determine the effectiveness of both recipes. Customers should include failed tests, environment calibration and differences in additional workpieces in actual engineering costs. Simulation can also be used to identify failure conditions for targeted real-data collection. If similar workstations can subsequently reuse the simulated scene and calibration results, initial development expenses can be spread across more projects.

### Which on-site tasks can engineering tools reduce?

Simulation and offline programming already have practical applications in industrial robot development. In March 2026, Siemens disclosed a proof of concept conducted with Valiant TMS, covering seven robots and 60 welding spots at an automotive body framing station. The customer estimated that conventional programming typically took around 90 hours. In the proof of concept, automated motion-planning and interlocking tools took approximately 15 hours to create robot paths and demonstrate collision-free motion at the required cycle time.

**Exhibit 09    Offline programming time at an automotive workstation｜Valiant TMS proof of concept; Units: hours**

| Activity | Conventional engineering estimate | Tool-based proof of concept | Time difference |
| --- | ---: | ---: | ---: |
| Offline programming and path demonstration for 7 robots and 60 welding spots | 90 | 15 | 75 |

Sources: [\[13\]](#user-content-ref-13). Siemens Digital Industries Software customer case, March 17, 2026; the two figures are the customer's estimate of typical programming time and the actual path-creation time in the proof of concept.

The 75-hour difference is approximately 83.3% of the original estimated engineering time. This result indicates that shared software tools can substantially reduce offline programming work for a particular station when reusable equipment models, paths and constraints are available. The case concerns conventional industrial robot motion planning and provides a practical reference for comparing development and integration effort. Customers acquiring embodied AI platforms can similarly record the time required for model adaptation, control programming and interface development at the first station, then examine how much work is repeated at the next. Engineering time savings can translate into lower project costs or shorter delivery times when the actual workstation completes acceptance.

## 05　Development expenditure and software pricing

Software capabilities require ongoing investment in staff, computing resources, data and equipment. Where embodied-model revenue is not separately disclosed, company accounts offer an initial view of changes in model-related investment. Analysis still needs to distinguish group expense categories from individual research and development projects.

### Observable changes in research and development expenditure

**Exhibit 10    Unitree's R&D spending and its composition｜Group expenses and model project disclosure; Units: RMB 10,000, %**

| Metric | 2023 | 2024 | 2025 |
| --- | ---: | ---: | ---: |
| Group R&D expenses | 4,995.18 | 7,001.70 | 14,496.56 |
| Cloud computing rental and cloud-service expenses | — | 122.78 | 1,515.43 |
| Cloud-related expenses as a share of group R&D expenses | — | 1.75% | 10.45% |
| R&D spending on the multimodal general-purpose embodied AI foundation-model project | 243.73 | 488.31 | 2,104.24 |

Sources: [\[14\]](#user-content-ref-14). Unitree's prospectus dated August 14, 2026, PDF pages 218–219. Dashes indicate that the company did not list an amount in the original table.

In 2025, Unitree's group R&D expenses increased by RMB 74,948,600 from the previous year. Within this total, cloud computing rental and cloud-service expenses increased by RMB 13,926,500, rising from 1.75% to 10.45% of group R&D expenses. The company explains that greater investment in foundation-model research in 2025 increased related computing expenditure. Looking at the multimodal general-purpose embodied AI foundation-model project separately disclosed in the same filing, annual R&D expenses for the project also rose from RMB 4,883,100 to RMB 21,042,400. The prospectus lists the project as ongoing, with a budget of RMB 43 million. Group cloud expenses and model project expenses are classified by expense nature and project, respectively; estimating one model's computing requirements and spending requires its actual bills and allocation records.

The company subsequently released its WLA model for manipulation across robots and corresponding open-source code. Together, the disclosures establish actual R&D spending and milestone model releases. To evaluate the commercial return on this research, companies also need to track whether the models and development platforms reduce later customization work and generate software licensing or service revenue from customers.

### Pricing models and revenue quality

**Exhibit 11    How software and services are priced and used｜Official products and company disclosures; Units: licence multiples, countries**

| Company or product | Disclosed pricing or commercial approach | Revenue scope to distinguish |
| --- | --- | --- |
| Physical Intelligence Pi API beta | Began beta access to robot-data uploads, hosted fine-tuning and inference in October 2026 | Track pricing arrangements and actual customer usage as the service develops |
| Google Gemini Robotics ER 2 Preview | Standard paid API pricing based on input and output tokens | A vision-language reasoning endpoint, rather than the cost of the complete robotic operation |
| Agility Robotics | RaaS includes equipment, software and support; equipment buyers may also receive ongoing software and maintenance | Software, maintenance and field services may be delivered together; financial disclosure determines separately recognized revenue |
| Siemens Eigen Engineering Agent | Company reports that global paid licenses more than tripled from July to October 2026, covering more than 30 countries | Paid adoption of industrial automation engineering tools; separate robotics-model revenue is not disclosed |

Sources: [\[15\]](#user-content-ref-15)[\[16\]](#user-content-ref-16)[\[17\]](#user-content-ref-17)[\[19\]](#user-content-ref-19).

Pi API allows equipment companies to upload data, fine-tune models through the platform and run those models on their own robots via hosted inference. Evaluation results can inform subsequent data collection. Google's embodied reasoning endpoint is priced by token usage. The former describes a development and deployment service, while the latter offers an explicit measure of inference consumption. When buying software, customers should compare costs against actual calls, periods of availability, version upgrades and support obligations.

Agility Robotics' registration filings also disclose commercial arrangements. In an earlier illustrative unit-economics example for Digit 5, management assumes a monthly RaaS fee of US$8,500, including related software and maintenance, and estimates an annual software and maintenance subscription of approximately US$36,000 per robot for customers purchasing the equipment. Both figures are management's illustrative assumptions for future commercial conditions. In the actual financial notes for the first nine months of 2026, the company recognized US$358,198 in deployment and professional services revenue and US$1,244 in repair and maintenance revenue; robot sales revenue was US$0 in this period. [\[17\]](#user-content-ref-17)[\[18\]](#user-content-ref-18) The financial notes do not separately disclose software sales revenue. Investors should measure business progress against actual service contracts, accepted and operational sites, and recognized revenue.

### An illustrative calculation of high-level inference costs

According to Google's official pricing page, Gemini Robotics ER 2 Preview is a vision-language endpoint for understanding environments and orchestrating tasks. Standard paid usage through December 31, 2026, costs US$1 per million input tokens and US$5 per million output tokens, including thinking tokens. The announced rates from January 1, 2027, are US$2 and US$10, respectively. [\[16\]](#user-content-ref-16) Lower-level action models, local control and hardware remain responsibilities of the deployment solution.

**Exhibit 12    Token-based costs for high-level inference｜Official rates and illustrative usage; Units: USD, million tokens**

| Item | Standard rates through December 31, 2026 | Announced standard rates from January 1, 2027 |
| --- | ---: | ---: |
| Per million input tokens | 1 | 2 |
| Per million output tokens (including thinking tokens) | 5 | 10 |
| 10,000 initiated billable operations per month, 3 base requests per operation, 0% requiring an additional retry | 120 | 240 |
| Same number of operations, 20% requiring 1 additional retry request | 128 | 256 |
| Same number of operations, 50% requiring 1 additional retry request | 140 | 280 |

Sources: [\[16\]](#user-content-ref-16). Only the rates are official; operation volumes, requests and token usage are illustrative assumptions.

Suppose each high-level inference request contains 2,000 input tokens and 400 output tokens, including thinking tokens. If 20% of operations require one additional retry, monthly calls reach 32,000, using 64 million input tokens and 12.8 million output tokens. At the standard rates applicable at the end of 2026, the monthly cost is 64 × 1 + 12.8 × 5 = US$128, or approximately US$0.0128 per initiated operation. Cost allocated to each physically accepted operation equals US$128 divided by the actual number of accepted operations in that month (if positive); the scenario has no such acceptance count. A 20% retry share is not a final failure rate, and success rates from other experiments cannot supply this missing denominator. Supplementary worksheet S1 shows the calculation. At the announced rates for the following period, the cost is US$256. Changing models or increasing input from on-site observations may alter actual token usage. Companies should calculate expenses using actual bills and task acceptance records.

The calculation covers only high-level inference. It excludes low-level action models, local equipment, internet connectivity, integration, human monitoring, additional tool calls and on-site maintenance. It also assumes no alternative pricing conditions such as caching or batching. In deployment, the API's cost should be assessed alongside latency, availability and local control capability as part of the cost and stability of the complete operation.

### An operating benchmark from mature industrial software

Existing automation equipment can generate a long-term software and maintenance business. For example, warehouse automation company Symbotic reports software maintenance and support revenue and corresponding direct costs as distinct revenue categories, making it possible to observe how this service business develops after equipment begins operation.

**Exhibit 13    Recurring software maintenance revenue from operational warehouse systems｜Symbotic financial disclosure; Units: USD thousands, systems, %**

| Metric | FY2025 | FY2026 |
| --- | ---: | ---: |
| Software maintenance and support revenue | 29,602 | 51,574 |
| Cost of software maintenance and support revenue | 8,291 | 12,916 |
| Corresponding gross profit (calculated) | 21,311 | 38,658 |
| Corresponding gross margin (calculated) | 71.99% | 74.96% |
| Operational systems covered by relevant contracts | 48 | 59 |
| Software maintenance and support share of group revenue (calculated) | 1.32% | 1.84% |

Sources: [\[20\]](#user-content-ref-20). Form 10-K dated November 23, 2026, management discussion and revenue recognition policy; FY2025 and FY2026 ended September 27 and September 26, respectively.

In FY2026, Symbotic's software maintenance and support revenue increased by US$21,972 thousand, approximately 74.2% year on year. Operational systems covered by such contracts increased from 48 to 59, while the corresponding gross margin increased by approximately 2.97 percentage points. The company explains that these services include software support, updates and upgrades, with most maintenance arrangements spanning longer contract periods. For a mature automation platform, this business rests on operational systems that require ongoing support.

Symbotic's warehouse automation systems differ from embodied AI humanoid robots and their foundation models. Its software maintenance revenue also includes support services. This case illustrates how industrial software can generate recurring fees after equipment deployment; its gross margin is not used to estimate the standalone software business of other robot companies. Emerging companies can instead track whether customers achieve lasting production benefits, whether existing customers renew services, and whether an expanding base of operational systems generates additional software and service revenue while support costs remain controlled.

## 06　The economics of software reuse across sites

Software reuse across sites can avoid repeated development of common features, including data formats, action interfaces, workflow configuration and failure-handling logic. Actual deployments still require checks on workpieces, equipment parameters, on-site networks and acceptance criteria. Software companies can progressively save reusable engineering and maintenance resources while planning physical validation for the conditions at each site.

Suppose a software integration team deploys an operation with clearly defined acceptance criteria at multiple independent sites. Under one approach, it implements adaptation separately at each site. Under the other, it first invests in a common platform and foundational features, then carries out adaptation and on-site validation at each site. The following calculation compares costs in the first deployment year of both approaches, assuming that each site satisfies the same quality and safety standards. Common expenditures, such as equipment purchases and customer equipment operating costs, are excluded from the difference.

**Exhibit 14    A common platform reduces repeated development while preserving on-site validation｜Illustrative scenario; Units: RMB 10,000, hours, RMB/hour**

| Item | Independent development at each site | Shared development and deployment |
| --- | ---: | ---: |
| Initial one-time common development expenditure | 0 | 30.0 |
| Software adaptation hours per site | 320 | 80 |
| Physical workstation validation hours per site | 80 | 80 |
| Fully loaded personnel cost per engineering hour | 300 | 300 |
| First-year inference and operational support per site | 1.5 | 1.5 |
| Incremental cost per site | 13.5 | 6.3 |

Source: Author’s scenario for Exhibit 14. See the accompanying workbook for inputs and calculations.

Independent development requires 400 engineering hours per site at a cost of RMB 120,000, plus RMB 15,000 in first-year operational expenses. Shared development still requires 160 engineering hours per site at a cost of RMB 48,000 and the same operational expenses. The shared approach saves approximately RMB 72,000 for each additional site, but incurs RMB 300,000 in common development expenditure at the start. As the number of sites grows, more projects can share this initial cost. If the customer base remains small, the shared approach may initially cost more per site.

**Exhibit 15    Initial development investment is spread across additional sites｜Illustrative scenario; Units: RMB 10,000/site**

![First-year average costs of independent site development and a shared software platform at different numbers of sites](assets/software-reuse.en.svg)

Source: Author’s scenario for Exhibit 15. See the accompanying workbook for inputs and calculations.

If 5 sites all pass the same operational acceptance test, total independent development costs are RMB 675,000. For the shared approach, costs in units of RMB 10,000 are 30 + 5 × 6.3 = 61.5, or RMB 123,000 per site. If deployment expands to 10 sites, the shared approach costs RMB 930,000 in total and RMB 93,000 on average per site; the independent approach remains at RMB 135,000 per site. The initial fixed investment is progressively offset by savings of RMB 72,000 per site. At least 5 accepted sites are therefore required for the shared approach to cost less than independent development in its first year.

For a budget covering five accepted sites, keep the shared development cost at RMB 300,000, the engineering rate at RMB 300 per hour, physical validation at 80 hours per site and first-year operational support at RMB 15,000 per site. At an average of 120 adaptation hours per site, both alternatives cost RMB 675,000; strict savings require less than 120 hours. At the baseline 80 adaptation hours per site, if only four sites are accepted, shared development costs RMB 552,000 rather than RMB 540,000, a RMB 12,000 premium; acceptance at all five sites saves RMB 60,000. Compare sites actually accepted under the same standards and first-year support scope, not orders; these savings are not software revenue or renewal data. Supplementary worksheet S2 allows adaptation hours to vary.

**Exhibit 16    Greater differences between sites reduce the value of reuse｜Illustrative scenario; Units: hours, RMB 10,000, sites**

| Actual shared-platform adaptation hours per site | Cost per additional site | Savings per site vs. independent development | Minimum sites required in year one |
| --- | ---: | ---: | ---: |
| 80 | 6.3 | 7.2 | 5 |
| 160 | 8.7 | 4.8 | 7 |
| 240 | 11.1 | 2.4 | 13 |

Source: Author’s scenario for Exhibit 16. See the accompanying workbook for inputs and calculations.

If different equipment, vision systems or processes require additional adaptation time, the common development investment is harder to recover. For example, as adaptation increases from 80 hours to 160 hours per site, the cost of adding a shared-platform site increases to RMB 87,000 even if independent physical validation remains at 80 hours. With the same common development cost, at least 7 sites are required for total shared costs to be lower than independent development. When the eventual customer base is uncertain and tasks change frequently, companies should first identify which development modules are reusable, maintain resources for physical validation and exception handling, and then determine the initial shared development investment.

These scenarios independently calculate software engineering costs, while the data-collection and API scenarios have their own assumptions and cost boundaries. The cost advantage in real projects should be assessed using engineering hours at completed sites, contract revenue at each site, remaining customization work and subsequent maintenance records.

## 07　Data rights and platform delivery

Open data and models can reduce the work of preparing training resources from scratch. Actual customer data also involves its origin, processing permissions, contractual arrangements and information about business operations. The Open X-Embodiment repository specifies Apache 2.0 for its software code and CC BY 4.0 for other repository materials. The AgiBot World Beta data card displays a community licence of CC BY-NC-SA 4.0, which includes a non-commercial-use restriction. NVIDIA's GR00T N1.7 repository specifies Apache 2.0 for code and the NVIDIA Open Model License for model weights. Companies should verify the actual files they use, the specific dataset sources and applicable licensing terms. To use data licensed only for non-commercial use in commercial training, they must first obtain authorization from the relevant rights holders. Reuse of on-site customer data must also be determined according to contracts and the actual scope of permitted use. [\[22\]](#user-content-ref-22)[\[6\]](#user-content-ref-6)[\[24\]](#user-content-ref-24)

China's recommended industry standard YD/T 6771-2026 on quality requirements and evaluation methods for embodied AI datasets took effect on November 1, 2026. It provides a reference for data-quality verification and evaluation. If information includes images of identifiable people, the legal basis for processing must also be established under the Personal Information Protection Law of the People's Republic of China. The requirements for entrusted processing and providing information to another processor should be considered separately according to the actual processing relationship. Applicable rules need to be assessed against specific contracts and data-processing activities. [\[21\]](#user-content-ref-21)[\[23\]](#user-content-ref-23)

**Exhibit 17    Linking software procurement and delivery requirements to verifiable responsibilities｜Contract and delivery checklist**

| Matter to agree | Documents and evidence to obtain at procurement | Operating significance |
| --- | --- | --- |
| Data source and scope of use | Collection authorization, data categories, processing purposes and reuse permissions | Reduce later loss of data usability, rework and reacquisition |
| Data quality and version | Task labels, equipment details, screening records and separation of training and held-out test data | Facilitate repeated testing and investigation of model changes |
| Equipment and model software interfaces | Robot version, model-update arrangements, and responsibility for local control and integration | Reduce repeat adaptation when replacing equipment or upgrading software |
| On-site acceptance and exception handling | Task passing criteria, human takeover records, and failure and maintenance arrangements | Establish when production can begin and support continuous operation |
| Service charges and renewals | Pricing units, service term, additional delivery expenses, and handling of data and equipment upon exit | Help assess the customer budget and supplier's actual long-term obligations |

Source: Author’s analytical framework based on the cases in this report (Exhibit 17).

Maintaining task and version records during data collection helps R&D teams identify failures for particular objects or on-site conditions. Customers should also establish whether their process data may be used to train for other customers, who retains records of abnormal operations, and how regression testing will be performed on-site if a supplier changes a model. Clear, enforceable arrangements and ongoing maintenance help platform companies reduce repeat integration work while protecting customer data and production stability.

## 08　Conclusions and outlook

### Principal findings

A higher experimental success rate, a paid training-data order and a renewed software contract are three different outcomes. Public evidence documents the first two. Repeatable factory software revenue turns on adaptation hours at the next site, acceptance against the same standard, and whether the customer renews.

**First, sharing data and models is improving robots' ability to adapt to new tasks, while industrial operations still require independent validation.** In AgiBot's GE-Act 2.0 experiment, task success improved by 27.0 and 17.7 percentage points on the two robots as joint-training data increased. Physical Intelligence's latest model also improved its research-defined capability for sequential tasks. The Mercedes-Benz parts kitting proof of concept shows that embodied reasoning and action models can work together in a specific real production workflow. As models improve, customers can prioritize physical acceptance tests for repetitive work with similar equipment interfaces and clearly defined demand, tracking software reuse through adaptation hours and consistent accepted output. [\[1\]](#user-content-ref-1)[\[2\]](#user-content-ref-2)[\[3\]](#user-content-ref-3)

**Second, data engineering and training infrastructure have generated concrete procurement and paid-service cases; investment should be measured against deliverable data quality and customer orders.** Nexscient disclosed a project involving over 28,000 hours of accepted and paid video data. Chinese research procurement notices included approximately RMB 2.9462 million in data-collection services and RMB 28.4728 million in training-platform rental services. Unitree's group cloud computing and cloud-service expenses rose significantly in 2025, and the company disclosed continued growth in R&D spending on its embodied AI model project. These facts show that training data and computing resources are entering actual R&D and procurement budgets. Different data types still need corresponding quality screening and physical workstation validation. Sustained commercial returns depend on whether customers continue using services in subsequent projects. [\[9\]](#user-content-ref-9)[\[11\]](#user-content-ref-11)[\[12\]](#user-content-ref-12)[\[14\]](#user-content-ref-14)

Under the illustrative data-collection scenario, initial development using mixed real and simulated records costs RMB 23,750 less than all-real collection. If actual validation requires an additional RMB 30,000, the total exceeds that of the all-real approach. This comparison illustrates that the value of simulation and data reuse depends on the extent to which they reduce remeasurement and additional real-robot training, in addition to the number of records they generate. Customers can compare training recipes against the same held-out tests and workstation quality standards.

**Third, software revenue growth depends on actual deployment and marginal service costs.** Embodied AI model companies are exploring paid services through hosted fine-tuning and inference, equipment sales with software support and other models. Established industrial engineering tools and mature warehouse automation companies already report paid licensing, maintenance revenue and operational system counts. In the illustrative first-year multi-site scenario, shared development begins to save costs once 5 sites pass the same task acceptance criteria, and average costs at 10 sites fall to RMB 93,000. If adaptation time rises to 240 hours per site, at least 13 sites are required. With five sites, average adaptation time must be below 120 hours per site for strict savings. Future business analysis of embodied AI software should focus on actual revenue from new sites, development reuse, technical support costs and contract renewals. [\[15\]](#user-content-ref-15)[\[19\]](#user-content-ref-19)[\[20\]](#user-content-ref-20)

### Outlook

**Near term (approximately one year): Combining model evaluation with real operations.** New models and training platforms are offering more adaptation tools. Customers can prioritize establishing test sets for specific repetitive tasks, defining failures, human takeovers and productive work hours, and recording real-data and engineering costs for the first launch. Once model developers achieve incremental improvements, they should verify that these results can be sustained through peak demand, differing batches and maintenance arrangements at customer workstations. Data-service suppliers should assess order stability using acceptable records and actual repeat orders.

**Medium term (approximately one to three years): Reusing data and software modules.** If equipment interfaces, data records and model adaptation can become standardized across adjacent workstations, similar equipment and different customers, data, workflows and software from the first project may reduce engineering costs on subsequent deployments. Simulation tools can continue to improve scene reproduction and exception testing, helping companies collect scarce real-world examples more selectively. Changes in versions still require physical workstation validation. Customers can allocate expansion procurement budgets based on the number of independently accepted sites, renewal rates and average support hours.

**Long term (more than three years): Complete platforms and ongoing services.** The long-term development of embodied AI software platforms requires a substantial base of operational deployments that can reliably perform production tasks. If models become reusable across more equipment and tasks while developing in tandem with reliable supply, on-site control and service capabilities, software companies may generate more stable recurring operational revenue alongside one-time development revenue. If different embodiments, safety requirements or physical environments remain difficult to accommodate, the fixed costs of shared development and ongoing maintenance may continue to constrain returns. Long-term investment should therefore be reassessed against changes in actual task progress, accepted output, equipment integration hours, contract renewals and collections.

### Decision and monitoring indicators

**Exhibit 18    Commercial progress to verify over time｜Suggested monitoring framework**

| Question | Indicators to verify at the next stage | Decision |
| --- | --- | --- |
| Do new models create practical value? | New-version evaluation on the same embodiment and task, accepted physical workstation output, safety and human intervention | Expand testing after meeting the same workstation criteria |
| Are purchased data effective? | Acceptance, actual costs and held-out test performance for real video, robot trajectories and simulation separately | Expand procurement for data with verifiable origin and demonstrated improvement |
| Does a shared platform reduce engineering costs? | Actual adaptation, integration and physical validation hours at subsequent independent sites | Adjust common-platform investment based on actual reuse |
| Can customer payments be sustained? | Recognized service revenue, customer systems in deployment, renewals and operating costs | Expand in line with contract performance, collections and gross profit |
| Are responsibilities for data and software clear? | Authorized uses, version traceability, workplace risk assessment and regression testing after model updates | Deploy once rights and acceptance requirements are satisfied |

Source: Author’s analytical framework based on the cases in this report (Exhibit 18).

The commercial value of embodied AI software ultimately depends on concrete tasks: data that can be lawfully obtained and continually used to improve models; models that satisfy acceptance criteria on physical equipment and at actual workstations; and software development, deployment and support costs that can be shared as more customers adopt the technology. Suppliers that make repeatable, verifiable progress in these areas have stronger grounds for expanding R&D and commercial investment.

### Research scope and methodology

This report is based on model research, customer cases, company disclosures, procurement notices and public regulations available as of December 2026. Training stages, data types, experimental tasks and evaluation metrics follow the definitions in the original research. Proofs of concept are distinguished from sustained production. Company income and expenses follow the relevant consolidated or product-category disclosures.

The data-collection, inference-usage and software-reuse models are separate illustrative scenarios. Real workstations should be retested against the same quality, safety and task requirements. The examples exclude unspecified equipment, additional software and financing expenses and do not constitute product quotations, profit forecasts or specific investment advice.

## Sources

<a name="ref-1"></a><a name="user-content-ref-1"></a>

[1] [AGIBOT GE-Act research team: GE-Act 2.0: Pretraining and Scaling a World-Action Model for Robotic Manipulation](https://arxiv.org/html/2609.05588v3)  2026-10-24 (v3)

<a name="ref-2"></a><a name="user-content-ref-2"></a>

[2] [Physical Intelligence: π1: Expanding the Horizon of Physical Autonomy](https://www.pi.website/blog/pi1)  2026-12-16

<a name="ref-3"></a><a name="user-content-ref-3"></a>

[3] [Google DeepMind: Gemini Robotics 2.5 accelerates real-world general dexterity](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/)  2026-11-10

<a name="ref-4"></a><a name="user-content-ref-4"></a>

[4] [Unitree Robotics: UnifoLM-WLA-1.0 code and model README](https://github.com/unitreerobotics/unifolm-wla/blob/baa49078de7f600c959b67a32653aa9392609d28/README.md)  2026-09-29 (pinned commit)

<a name="ref-5"></a><a name="user-content-ref-5"></a>

[5] [Open X-Embodiment Collaboration: Open X-Embodiment: Robotic Learning Datasets and RT-X Models](https://robotics-transformer-x.github.io/)  2023-10; ICRA 2024

<a name="ref-6"></a><a name="user-content-ref-6"></a>

[6] [AgiBot World: AgiBot World Beta dataset documentation](https://huggingface.co/datasets/agibot-world/AgiBotWorld-Beta)  2025-03-01

<a name="ref-7"></a><a name="user-content-ref-7"></a>

[7] [NVIDIA: Develop Humanoid Robot Policies End-to-End with NVIDIA Isaac GR00T](https://developer.nvidia.com/blog/develop-humanoid-robot-policies-end-to-end-with-nvidia-isaac-gr00t/)  2026-07-07

<a name="ref-8"></a><a name="user-content-ref-8"></a>

[8] [Hugging Face: LeRobot documentation](https://huggingface.co/docs/lerobot/index)  Accessed 2026-12-24

<a name="ref-9"></a><a name="user-content-ref-9"></a>

[9] [Nexscient (SEC): Form 8-K exhibit announcing completion of an egocentric video project for a robotics AI customer](https://www.sec.gov/Archives/edgar/data/1976663/000147793226007366/nexscient_ex991.htm)  2026-12-02

<a name="ref-10"></a><a name="user-content-ref-10"></a>

[10] [Nexscient (SEC): Form 10-Q for the quarter ended September 30, 2026](https://www.sec.gov/Archives/edgar/data/1976663/000147793226007046/nexscient_10q.htm)  2026-11-16

<a name="ref-11"></a><a name="user-content-ref-11"></a>

[11] [International Digital Economy Academy (IDEA): Award for embodied AI data-collection technical services](https://www.idea.edu.cn/news/11549.html)  2026-07-31

<a name="ref-12"></a><a name="user-content-ref-12"></a>

[12] [International Digital Economy Academy (IDEA): Award for Futian Laboratory embodied AI model-training platform rental services](https://www.idea.edu.cn/news/11533.html)  2026-07-23

<a name="ref-13"></a><a name="user-content-ref-13"></a>

[13] [Siemens Digital Industries Software: Valiant TMS shows benefits of Siemens and Realtime Robotics partnership](https://blogs.sw.siemens.com/en-US/tecnomatix/valiant-tms-shows-benefits-of-siemens-and-realtime-robotics-partnership/)  2026-03-17

<a name="ref-14"></a><a name="user-content-ref-14"></a>

[14] [Unitree Robotics: Prospectus](https://static.cninfo.com.cn/finalpage/2026-08-14/1225472621.PDF#page=218)  2026-08-14

<a name="ref-15"></a><a name="user-content-ref-15"></a>

[15] [Physical Intelligence: Frontier Models for Every Robot: Announcing our API beta](https://www.pi.website/blog/api-beta)  2026-10-13

<a name="ref-16"></a><a name="user-content-ref-16"></a>

[16] [Google: Gemini Developer API pricing: Gemini Robotics ER 2 Preview](https://ai.google.dev/gemini-api/docs/pricing#gemini-robotics-er-2)  Accessed 2026-12-24

<a name="ref-17"></a><a name="user-content-ref-17"></a>

[17] [Agility Robotics (SEC): Form S-1/A, Amendment No. 1](https://www.sec.gov/Archives/edgar/data/2074973/000121390026120842/ea0312344-s1a1_agility.htm)  2026-11-16

<a name="ref-18"></a><a name="user-content-ref-18"></a>

[18] [Agility Robotics and Churchill XI (SEC): Digit 5 illustrative unit economics in Form S-4/A](https://www.sec.gov/Archives/edgar/data/2074973/000121390026105334/ea0297114-05.htm)  2026-09-30

<a name="ref-19"></a><a name="user-content-ref-19"></a>

[19] [Siemens: Eigen Engineering Agent triples paid licenses – moves into chemicals and pharma](https://press.siemens.com/global/my/node/7506)  2026-11-24

<a name="ref-20"></a><a name="user-content-ref-20"></a>

[20] [Symbotic (SEC): Form 10-K, fiscal year ended September 26, 2026](https://www.sec.gov/Archives/edgar/data/1837240/000183724026000049/sym-20260926.htm)  2026-11-23

<a name="ref-21"></a><a name="user-content-ref-21"></a>

[21] [National Public Service Platform for Standards Information: YD/T 6771-2026, Artificial Intelligence – Key foundational technologies – Quality requirements and evaluation methods for embodied intelligence datasets](https://std.samr.gov.cn/hb/search/stdHBDetailed?id=5A166B0E8C472BDAE06397BE0A0A0423)  2026-07-15

<a name="ref-22"></a><a name="user-content-ref-22"></a>

[22] [Google DeepMind / Open X-Embodiment: Open X-Embodiment repository license](https://github.com/google-deepmind/open_x_embodiment/blob/main/README.md#license)  Accessed 2026-12-24

<a name="ref-23"></a><a name="user-content-ref-23"></a>

[23] [National People's Congress: Personal Information Protection Law of the People's Republic of China](https://wb.flk.npc.gov.cn/flfg/PDF/f67af9f12e1b4c83a998cf5a876ce0e4.pdf#page=3)  2021-08-20

<a name="ref-24"></a><a name="user-content-ref-24"></a>

[24] [NVIDIA: Isaac-GR00T N1.7 code and model-weight licenses](https://github.com/NVIDIA/Isaac-GR00T/blob/1e50c01631e5f0d816b6fb2d8ee40ce11f7362af/README.md#license)  2026-11-10 (pinned commit)

## Related regulatory and exchange disclosures

[Nexscient: December 2, 2026 announcement on its data project (SEC)](https://www.sec.gov/Archives/edgar/data/1976663/000147793226007366/nexscient_ex991.htm)

[Unitree Robotics: Prospectus (R&D expense disclosures)](https://static.cninfo.com.cn/finalpage/2026-08-14/1225472621.PDF#page=218)

[Agility Robotics: Form S-1/A (SEC)](https://www.sec.gov/Archives/edgar/data/2074973/000121390026120842/ea0312344-s1a1_agility.htm)

[Symbotic: FY2026 Form 10-K (SEC)](https://www.sec.gov/Archives/edgar/data/1837240/000183724026000049/sym-20260926.htm)

[National Public Service Platform for Standards Information: Quality requirements and evaluation methods for embodied intelligence datasets](https://std.samr.gov.cn/hb/search/stdHBDetailed?id=5A166B0E8C472BDAE06397BE0A0A0423)

## Image credit

[Robot arm works on a small component in a lab setting](https://commons.wikimedia.org/wiki/File:Robot_arm_works_on_a_small_component_in_a_lab_setting.jpg)[ · Nenad Stojković (Shixart1985)](https://nenadstojkovicart.com/image?id=19431794766a0f68650495b3.36676273)[ · CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) · Original photograph proportionally cropped and resized. A robot arm handles a component at a lab bench equipped with a monitor.
