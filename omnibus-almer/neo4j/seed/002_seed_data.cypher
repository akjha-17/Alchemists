// ============================================================================
// DOC-001 - Functional Requirements Specification
// ============================================================================

CREATE
(doc1:Document {
document_id: 'DOC-001',
title: 'Functional Requirements Specification',
document_type: 'Business',
source_system: 'SharePoint',
version: '1.0',
url: 'https://sharepoint.com/docs/doc-001'
}),

(sec001:DocumentSection {
section_id: 'DOC001_SEC01',
title: 'Sample Registration',
section_order: 1,
content: '### Sample Registration

Sample registration represents the first stage of the laboratory testing lifecycle. Biological samples arrive from hospitals, collection centers, physician offices, and partner laboratories. Before testing activities can begin, each sample must be uniquely identified and associated with the correct patient and clinical context.

The registration process captures patient demographics, ordering physician information, collection details, sample type, and priority level. Once registered, a sample receives a unique accession number that serves as the primary identifier throughout its lifecycle within the laboratory.

Accurate registration is critical because all downstream testing, reporting, auditing, and compliance activities depend upon the information captured during this stage.',
embedding_vector: []
}),

(sec002:DocumentSection {
section_id: 'DOC001_SEC02',
title: 'Sample Accessioning',
section_order: 2,
content: '### Sample Accessioning

Following registration, samples enter the accessioning process. This stage confirms that a received sample is suitable for laboratory processing and that all required information has been provided.

Laboratory personnel review sample integrity, labeling, collection details, and supporting documentation before a sample is accepted into testing workflows. Samples that do not meet laboratory standards may be rejected, quarantined, or returned for recollection depending on laboratory policies.

Accessioning establishes the operational starting point for laboratory processing and ensures that testing resources are allocated only to valid samples.',
embedding_vector: []
}),

(sec003:DocumentSection {
section_id: 'DOC001_SEC03',
title: 'Test Order Management',
section_order: 3,
content: '### Test Order Management

Laboratory testing is organized around test orders that define the diagnostic analyses to be performed on a sample.

A test order may contain a single laboratory test or a collection of related tests requested as part of a diagnostic panel. Test orders are associated with patients, samples, ordering providers, and responsible laboratory departments.

Throughout the testing lifecycle, test orders serve as the primary mechanism for tracking requested work, laboratory workload, processing status, and reporting obligations.

Effective management of test orders ensures traceability from the original clinical request through final result delivery.',
embedding_vector: []
}),

(sec004:DocumentSection {
section_id: 'DOC001_SEC04',
title: 'Result Entry',
section_order: 4,
content: '### Result Entry

Result entry represents the process through which laboratory observations and measurements are recorded within the system.

Laboratory personnel enter results produced by diagnostic instruments, manual testing procedures, or external reference laboratories. Depending on the nature of the test, results may consist of numeric measurements, textual observations, categorical findings, images, or supporting attachments.

Result entry serves as the foundation for subsequent quality review and clinical interpretation activities. Maintaining accurate and complete result information is essential to ensuring reliable patient outcomes.',
embedding_vector: []
}),

(sec005:DocumentSection {
section_id: 'DOC001_SEC05',
title: 'Result Validation',
section_order: 5,
content: '### Result Validation

Before laboratory findings can be released, entered results undergo validation to verify quality, consistency, and completeness.

Validation activities focus on identifying missing information, unexpected values, instrument inconsistencies, and potential data entry errors. Laboratory personnel review submitted results within the context of reference ranges, testing methodologies, and established quality procedures.

Validation acts as a quality control checkpoint that helps ensure laboratory findings are suitable for clinical use and downstream reporting.',
embedding_vector: []
}),

(sec006:DocumentSection {
section_id: 'DOC001_SEC06',
title: 'Result Approval',
section_order: 6,
content: '### Result Approval

Result approval is the final quality assurance stage before laboratory findings become part of the official patient record.

Authorized laboratory personnel review validated results and confirm that all required verification activities have been completed. Approval establishes accountability for released results and records the responsible reviewer as part of the laboratory audit trail.

Once approved, laboratory findings become available for reporting, clinical review, and integration with downstream healthcare systems.',
embedding_vector: []
}),

(sec007:DocumentSection {
section_id: 'DOC001_SEC07',
title: 'Report Generation',
section_order: 7,
content: '### Report Generation

Laboratory reports provide the primary mechanism for communicating test results to clinicians, healthcare providers, and external systems.

Reports combine patient information, test details, laboratory findings, reference ranges, and approval information into a format suitable for clinical interpretation. Reports may be delivered electronically, exported as documents, or transmitted through healthcare integration channels.

Generated reports represent the final output of the laboratory testing process and serve as an official record of diagnostic findings.',
embedding_vector: []
}),

(sec008:DocumentSection {
section_id: 'DOC001_SEC08',
title: 'User Authentication',
section_order: 8,
content: '### User Authentication

Authentication establishes the identity of users interacting with the laboratory system.

Laboratory environments typically involve multiple user groups including technicians, supervisors, quality managers, administrators, auditors, and support personnel. Authentication mechanisms ensure that users can be uniquely identified before accessing laboratory data and functionality.

Authentication records also contribute to compliance, auditability, and operational accountability by associating user actions with verified identities.',
embedding_vector: []
}),

(sec009:DocumentSection {
section_id: 'DOC001_SEC09',
title: 'Role-Based Access Control',
section_order: 9,
content: '### Role-Based Access Control

Different laboratory roles require access to different information and operational capabilities.

Role-based access control provides a mechanism for aligning system permissions with organizational responsibilities. Laboratory technicians, supervisors, quality personnel, auditors, and administrators interact with the system in different ways and require different levels of access.

Access control helps protect sensitive patient information, enforce segregation of duties, and ensure compliance with regulatory requirements governing laboratory operations.',
embedding_vector: []
}),

(sec010:DocumentSection {
section_id: 'DOC001_SEC10',
title: 'Audit Trail Requirements',
section_order: 10,
content: '### Audit Trail Requirements

Laboratory systems operate within highly regulated environments where accountability, traceability, and compliance are essential.

Audit trails provide a historical record of significant business events occurring within the system. These records capture user activities, data modifications, workflow transitions, and administrative actions throughout the lifecycle of laboratory operations.

Audit information supports regulatory inspections, quality investigations, operational reviews, incident investigations, and forensic analysis. As a result, audit records become a critical component of organizational governance and compliance programs.',
embedding_vector: []
}),

(doc1)-[:CONTAINS]->(sec001),
(doc1)-[:CONTAINS]->(sec002),
(doc1)-[:CONTAINS]->(sec003),
(doc1)-[:CONTAINS]->(sec004),
(doc1)-[:CONTAINS]->(sec005),
(doc1)-[:CONTAINS]->(sec006),
(doc1)-[:CONTAINS]->(sec007),
(doc1)-[:CONTAINS]->(sec008),
(doc1)-[:CONTAINS]->(sec009),
(doc1)-[:CONTAINS]->(sec010)

RETURN doc1;

// ============================================================================
// DOC-002 - Architecture Design Document
// ============================================================================

CREATE
(doc2:Document {
document_id: 'DOC-002',
title: 'Architecture Design Document',
document_type: 'Architecture',
source_system: 'SharePoint',
version: '1.0',
url: 'https://sharepoint.com/docs/doc-002'
}),

(sec011:DocumentSection {
section_id: 'DOC002_SEC01',
title: 'System Overview',
section_order: 1,
content: '### System Overview

The Laboratory Information Management System (LIMS) is implemented as a web-based platform that supports sample lifecycle management, laboratory operations, result processing, reporting, and compliance requirements.

The application follows a layered architecture that separates presentation, business logic, persistence, and integration concerns. This approach promotes maintainability, scalability, and traceability across laboratory workflows.

Core business capabilities include sample registration, test order management, result processing, report generation, authentication, authorization, and auditing.

The platform is designed to support multiple laboratory departments while maintaining a consistent operational model and centralized governance.',
embedding_vector: []
}),

(sec012:DocumentSection {
section_id: 'DOC002_SEC02',
title: 'API Layer Architecture',
section_order: 2,
content: '### API Layer Architecture

The API layer serves as the primary entry point into the application.

RESTful endpoints expose business capabilities such as sample registration, test order management, result processing, reporting, and user administration.

Controllers are responsible for request validation, authentication enforcement, authorization checks, and orchestration of downstream services.

Business logic is intentionally excluded from controllers to ensure consistent behavior across user interfaces, integrations, and automated workflows.

The API layer also serves as the integration point for external healthcare systems and reporting consumers.',
embedding_vector: []
}),

(sec013:DocumentSection {
section_id: 'DOC002_SEC03',
title: 'Business Services Architecture',
section_order: 3,
content: '### Business Services Architecture

Business services encapsulate laboratory workflows and domain-specific processing logic.

Services coordinate validation activities, workflow transitions, audit recording, notification generation, and interactions with persistence components.

Major service areas include:

* Sample Management
* Test Order Management
* Result Processing
* Report Generation
* User Management
* Notification Management
* Audit Management

Service boundaries are aligned with business capabilities to simplify ownership and future enhancement activities.',
embedding_vector: []
}),

(sec014:DocumentSection {
section_id: 'DOC002_SEC04',
title: 'Authentication & Authorization Architecture',
section_order: 4,
content: '### Authentication & Authorization Architecture

Authentication and authorization responsibilities are centralized within dedicated security services.

Authentication services validate user identity through credentials, multi-factor authentication, or federated identity providers.

Authorization services evaluate user permissions based on assigned roles and access policies.

Protected business operations rely upon centralized authorization decisions rather than implementing security checks individually within business modules.

This architecture promotes consistency, simplifies governance, and reduces security risk.',
embedding_vector: []
}),

(sec015:DocumentSection {
section_id: 'DOC002_SEC05',
title: 'Notification Architecture',
section_order: 5,
content: '### Notification Architecture

The notification subsystem manages communication generated by business events occurring within the laboratory platform.

Examples include:

* Sample processing updates
* Result approval notifications
* Report availability notifications
* Security alerts
* Administrative events

Notification delivery channels may include email, messaging systems, and external integration endpoints.

Notification processing occurs independently of primary business workflows to minimize operational impact on laboratory processing activities.',
embedding_vector: []
}),

(sec016:DocumentSection {
section_id: 'DOC002_SEC06',
title: 'Database Architecture',
section_order: 6,
content: '### Database Architecture

The persistence layer stores operational, security, and audit information required by the laboratory platform.

Core data domains include:

* Patients
* Samples
* Test Orders
* Test Results
* Reports
* Users
* Roles
* Audit Records

Relationships between these domains provide traceability from sample intake through result delivery.

The database architecture prioritizes data integrity, auditability, and historical traceability to support laboratory compliance requirements.',
embedding_vector: []
}),

(sec017:DocumentSection {
section_id: 'DOC002_SEC07',
title: 'Integration Architecture',
section_order: 7,
content: '### Integration Architecture

The platform supports integration with external healthcare and laboratory systems.

Typical integrations include:

* Electronic Health Record (EHR) systems
* Laboratory instruments
* Identity providers
* Notification providers
* Reporting consumers

Integration components are responsible for protocol translation, message validation, error handling, and operational monitoring.

The architecture isolates integration concerns from core business services to reduce coupling between external systems and internal workflows.',
embedding_vector: []
}),

(sec018:DocumentSection {
section_id: 'DOC002_SEC08',
title: 'Deployment Architecture',
section_order: 8,
content: '### Deployment Architecture

The platform is deployed as a collection of application services operating within a containerized environment.

Application instances are deployed behind load balancers and communicate with centralized database and messaging infrastructure.

Separate deployment environments support development, testing, validation, and production activities.

Operational monitoring, audit logging, and security scanning are integrated into deployment workflows to support reliability and governance objectives.

The deployment architecture is designed to support horizontal scaling, controlled release management, and operational resilience across multiple laboratory regions.',
embedding_vector: []
}),

(doc2)-[:CONTAINS]->(sec011),
(doc2)-[:CONTAINS]->(sec012),
(doc2)-[:CONTAINS]->(sec013),
(doc2)-[:CONTAINS]->(sec014),
(doc2)-[:CONTAINS]->(sec015),
(doc2)-[:CONTAINS]->(sec016),
(doc2)-[:CONTAINS]->(sec017),
(doc2)-[:CONTAINS]->(sec018)

RETURN doc2;


// ============================================================================
// DOC-003 - Sample Registration Standard Operating Procedure
// ============================================================================

CREATE
(doc3:Document {
document_id: 'DOC-003',
title: 'Sample Registration Standard Operating Procedure',
document_type: 'Operational',
source_system: 'SharePoint',
version: '1.0',
url: 'https://sharepoint.com/docs/doc-003'
}),

(sec019:DocumentSection {
section_id: 'DOC003_SEC01',
title: 'Register Sample',
section_order: 1,
content: '### Register Sample

Sample registration begins when a biological specimen is received by the laboratory from a healthcare provider, collection center, or external laboratory.

Laboratory personnel verify that accompanying documentation is present and that the sample container is clearly labeled. Relevant patient and order information is reviewed before registration activities begin.

During registration, the laboratory technician records patient details, ordering provider information, collection details, sample type, and processing priority. A unique accession number is assigned to the sample and becomes the primary identifier used throughout laboratory processing.

Upon successful registration, the sample becomes available for accessioning and downstream testing workflows.',
embedding_vector: []
}),

(sec020:DocumentSection {
section_id: 'DOC003_SEC02',
title: 'Validate Sample Metadata',
section_order: 2,
content: '### Validate Sample Metadata

Following registration, sample metadata is reviewed to ensure completeness and consistency.

Laboratory personnel verify that patient identifiers, collection dates, specimen types, and ordering information align with the accompanying requisition. Any discrepancies are investigated before the sample proceeds further in the laboratory process.

Common validation issues include incomplete patient information, missing collection timestamps, invalid specimen types, and duplicate registration attempts.

Accurate metadata is essential for maintaining traceability and ensuring that test results are associated with the correct patient record.',
embedding_vector: []
}),

(sec021:DocumentSection {
section_id: 'DOC003_SEC03',
title: 'Assign Laboratory',
section_order: 3,
content: '### Assign Laboratory

Once registration and validation activities are complete, samples are assigned to the appropriate laboratory department for processing.

Assignment decisions are based on factors such as requested tests, specimen type, laboratory specialization, and current workload.

Examples of receiving departments may include:

* Hematology
* Clinical Chemistry
* Microbiology
* Molecular Diagnostics
* Pathology

Assignment activities establish responsibility for subsequent testing workflows and allow laboratory managers to monitor operational workload distribution.',
embedding_vector: []
}),

(sec022:DocumentSection {
section_id: 'DOC003_SEC04',
title: 'Handle Registration Exceptions',
section_order: 4,
content: '### Handle Registration Exceptions

Not all received samples can proceed directly into laboratory processing.

Registration exceptions occur when samples are damaged, improperly labeled, missing documentation, contain conflicting patient information, or fail laboratory acceptance criteria.

When an exception is identified, laboratory personnel document the issue, notify the appropriate stakeholders, and determine the appropriate disposition of the sample.

Depending on organizational policies, a sample may be rejected, placed on hold pending clarification, or accepted with documented exceptions.

All exception handling activities are recorded to support traceability, quality management, and regulatory compliance requirements.',
embedding_vector: []
}),

(doc3)-[:CONTAINS]->(sec019),
(doc3)-[:CONTAINS]->(sec020),
(doc3)-[:CONTAINS]->(sec021),
(doc3)-[:CONTAINS]->(sec022)

RETURN doc3;


// ============================================================================
// DOC-004 - Result Processing Standard Operating Procedure
// ============================================================================

CREATE
(doc4:Document {
document_id: 'DOC-004',
title: 'Result Processing Standard Operating Procedure',
document_type: 'Operational',
source_system: 'SharePoint',
version: '1.0',
url: 'https://sharepoint.com/docs/doc-004'
}),

(sec023:DocumentSection {
section_id: 'DOC004_SEC01',
title: 'Enter Test Results',
section_order: 1,
content: '### Enter Test Results

Result entry begins when laboratory testing activities have been completed and findings are ready to be recorded within the laboratory system.

Results may originate from automated laboratory instruments, manual testing procedures, external reference laboratories, or specialized diagnostic equipment. Laboratory personnel are responsible for ensuring that the recorded information accurately reflects the observed findings.

Depending on the nature of the test, result information may include quantitative measurements, qualitative observations, interpretive comments, images, attachments, or supporting documentation.

Accurate result entry is essential because all downstream validation, approval, reporting, and clinical decision-making activities depend upon the information recorded during this stage.',
embedding_vector: []
}),

(sec024:DocumentSection {
section_id: 'DOC004_SEC02',
title: 'Validate Test Results',
section_order: 2,
content: '### Validate Test Results

Following result entry, laboratory personnel perform validation activities to assess the completeness, consistency, and reliability of recorded findings.

Validation activities may include comparison against reference ranges, review of quality control data, verification of instrument outputs, and confirmation that all required observations have been captured.

Unexpected values, missing information, inconsistent measurements, or quality concerns are investigated before results proceed further in the laboratory workflow.

Validation serves as a quality assurance checkpoint intended to reduce the risk of inaccurate or incomplete information reaching clinicians and patients.',
embedding_vector: []
}),

(sec025:DocumentSection {
section_id: 'DOC004_SEC03',
title: 'Approve Test Results',
section_order: 3,
content: '### Approve Test Results

Once validation activities have been completed, results are reviewed by authorized laboratory personnel responsible for final approval.

The approval process confirms that laboratory procedures have been followed, validation activities have been completed, and the resulting information is suitable for clinical use.

Approval establishes accountability for released laboratory findings and creates a formal record of the responsible reviewer, approval time, and supporting comments when required.

Approved results become part of the official laboratory record and are eligible for distribution through reporting channels.',
embedding_vector: []
}),

(sec026:DocumentSection {
section_id: 'DOC004_SEC04',
title: 'Release Approved Results',
section_order: 4,
content: '### Release Approved Results

Following approval, laboratory results are made available to authorized consumers through reporting and integration channels.

Result delivery may occur through generated laboratory reports, healthcare information systems, electronic medical records, secure messaging platforms, or external reporting interfaces.

Released results represent the final outcome of laboratory testing activities and may be consumed by physicians, specialists, healthcare organizations, researchers, and regulatory stakeholders.

The release process also ensures that result availability, delivery status, and distribution activities remain traceable for auditing, compliance, and operational support purposes.',
embedding_vector: []
}),

(doc4)-[:CONTAINS]->(sec023),
(doc4)-[:CONTAINS]->(sec024),
(doc4)-[:CONTAINS]->(sec025),
(doc4)-[:CONTAINS]->(sec026)

RETURN doc4;


// ============================================================================
// DOC-005 - Production Support Runbook
// ============================================================================

CREATE
(doc5:Document {
document_id: 'DOC-005',
title: 'Production Support Runbook',
document_type: 'Runbook',
source_system: 'SharePoint',
version: '1.0',
url: 'https://sharepoint.com/docs/doc-005'
}),

(sec027:DocumentSection {
section_id: 'DOC005_SEC01',
title: 'Incident Identification',
section_order: 1,
content: '### Incident Identification

Production incidents are events that negatively impact the availability, reliability, performance, security, or correctness of laboratory operations.

Incidents may be reported by laboratory personnel, monitoring systems, healthcare providers, external integrations, or operational support teams. Common indicators include application errors, workflow failures, processing delays, authentication problems, unexpected system behavior, and failed integrations.

Early identification is essential to minimize disruption to laboratory operations and reduce the risk of delayed testing, reporting, or clinical decision-making.

When an incident is identified, support personnel should record the observed symptoms, affected workflows, impacted users, and any known environmental conditions that may assist investigation activities.',
embedding_vector: []
}),

(sec028:DocumentSection {
section_id: 'DOC005_SEC02',
title: 'Incident Triage',
section_order: 2,
content: '### Incident Triage

Triage activities focus on understanding the scope, severity, and operational impact of an incident.

Support personnel assess which business processes are affected, determine whether the issue is localized or widespread, and identify any immediate risks to laboratory operations.

Particular attention should be given to workflows involving sample registration, result processing, result approval, and report generation, as these activities directly affect laboratory throughput and patient outcomes.

During triage, support teams establish incident severity, prioritize investigation activities, and coordinate communication with relevant stakeholders.',
embedding_vector: []
}),

(sec029:DocumentSection {
section_id: 'DOC005_SEC03',
title: 'Common Failure Scenarios',
section_order: 3,
content: '### Common Failure Scenarios

Several categories of operational issues are commonly encountered within laboratory environments.

Authentication failures may prevent users from accessing critical functionality.

Sample registration failures may prevent new specimens from entering laboratory workflows.

Result processing failures may delay validation, approval, or release of laboratory findings.

Integration failures may interrupt communication with external healthcare systems, laboratory instruments, or notification providers.

Performance degradation may cause increased response times, workflow delays, and reduced operational efficiency during periods of high laboratory activity.

Understanding these recurring failure patterns can significantly accelerate investigation and resolution activities.',
embedding_vector: []
}),

(sec030:DocumentSection {
section_id: 'DOC005_SEC04',
title: 'Recovery Procedures',
section_order: 4,
content: '### Recovery Procedures

Recovery activities focus on restoring normal laboratory operations while minimizing disruption to ongoing testing and reporting activities.

Support personnel should first verify the scope of impact and determine whether recovery actions can be performed safely without compromising data integrity or laboratory traceability requirements.

Recovery procedures may involve restarting application services, reprocessing failed transactions, restoring connectivity to external systems, recovering messaging infrastructure, or executing approved rollback activities.

All recovery actions should be documented to support post-incident review and future operational learning.',
embedding_vector: []
}),

(sec031:DocumentSection {
section_id: 'DOC005_SEC05',
title: 'Escalation Procedures',
section_order: 5,
content: '### Escalation Procedures

Some incidents require escalation beyond first-line operational support teams.

Escalation may be necessary when incidents involve critical business workflows, security concerns, data integrity risks, regulatory compliance implications, or prolonged service degradation.

Support personnel should engage the appropriate technical specialists, laboratory stakeholders, and management representatives based on the nature of the incident.

Escalation activities should include clear communication regarding current status, known impacts, ongoing investigation efforts, and expected next steps.

Effective escalation ensures that complex incidents receive appropriate expertise while maintaining visibility across affected stakeholders.',
embedding_vector: []
}),

(doc5)-[:CONTAINS]->(sec027),
(doc5)-[:CONTAINS]->(sec028),
(doc5)-[:CONTAINS]->(sec029),
(doc5)-[:CONTAINS]->(sec030),
(doc5)-[:CONTAINS]->(sec031)

RETURN doc5;


// ============================================================================
// DOC-006 - Security and Compliance Guidelines
// ============================================================================

CREATE
(doc6:Document {
document_id: 'DOC-006',
title: 'Security and Compliance Guidelines',
document_type: 'Specification',
source_system: 'SharePoint',
version: '1.0',
url: 'https://sharepoint.com/docs/doc-006'
}),

(sec032:DocumentSection {
section_id: 'DOC006_SEC01',
title: 'Authentication Standards',
section_order: 1,
content: '### Authentication Standards

Authentication establishes trust in the identity of users accessing the laboratory platform. Every interaction with protected system functionality should be attributable to a verified user identity.

User authentication mechanisms are expected to support organizational security requirements while maintaining usability for laboratory personnel operating in time-sensitive environments.

Authentication controls should be consistently applied across user interfaces, administrative functions, APIs, and external integrations. Authentication events contribute to auditability and support investigation activities when abnormal behavior or security concerns are identified.',
embedding_vector: []
}),

(sec033:DocumentSection {
section_id: 'DOC006_SEC02',
title: 'Authorization Standards',
section_order: 2,
content: '### Authorization Standards

Authorization governs what actions an authenticated user is permitted to perform within the system.

Access to patient information, laboratory workflows, administrative functions, and operational data should be aligned with business responsibilities and organizational policies. Users should only have access to the information and capabilities necessary to perform their assigned duties.

Authorization decisions should be consistently enforced across all application components to reduce the risk of unauthorized data access, workflow manipulation, or privilege escalation.

Periodic review of assigned permissions helps ensure continued alignment between operational responsibilities and granted access.',
embedding_vector: []
}),

(sec034:DocumentSection {
section_id: 'DOC006_SEC03',
title: 'Multi-Factor Authentication Requirements',
section_order: 3,
content: '### Multi-Factor Authentication Requirements

Multi-factor authentication provides an additional layer of protection for user accounts and sensitive laboratory operations.

Authentication factors may include knowledge-based credentials, possession-based devices, or approved identity verification mechanisms. The objective is to reduce the likelihood of unauthorized access resulting from compromised credentials.

Additional authentication requirements may be applied to administrative functions, privileged operations, security-sensitive workflows, and access originating from external networks.

Multi-factor authentication contributes to both security posture and regulatory compliance objectives.',
embedding_vector: []
}),

(sec035:DocumentSection {
section_id: 'DOC006_SEC04',
title: 'Audit Logging Standards',
section_order: 4,
content: '### Audit Logging Standards

Audit logging provides accountability and traceability across laboratory operations.

Significant business activities, administrative actions, authentication events, authorization decisions, configuration changes, and security-relevant events should generate audit records.

Audit records should provide sufficient detail to support operational investigations, compliance reviews, incident response activities, and forensic analysis.

The integrity and availability of audit information are critical because audit records often serve as the primary source of evidence during investigations and regulatory reviews.',
embedding_vector: []
}),

(sec036:DocumentSection {
section_id: 'DOC006_SEC05',
title: 'Data Retention Requirements',
section_order: 5,
content: '### Data Retention Requirements

Laboratory systems process information that may be subject to regulatory, legal, contractual, and organizational retention obligations.

Retention policies govern how long operational records, laboratory results, audit information, security records, and supporting documentation remain available for business and compliance purposes.

Retention practices should balance regulatory obligations, operational requirements, storage considerations, and privacy expectations.

Retention policies also influence archival processes, recovery procedures, and long-term information governance activities.',
embedding_vector: []
}),

(sec037:DocumentSection {
section_id: 'DOC006_SEC06',
title: 'Security Vulnerability Management',
section_order: 6,
content: '### Security Vulnerability Management

Security vulnerabilities may originate from application code, third-party dependencies, infrastructure components, container images, configuration errors, or external integrations.

Effective vulnerability management requires ongoing identification, assessment, prioritization, remediation, and verification activities.

Security findings should be evaluated within the context of business impact, exploitability, operational exposure, and potential effects on laboratory operations.

The vulnerability management process supports continuous improvement of the organization\'s security posture while reducing operational and compliance risks associated with known weaknesses.',
embedding_vector: []
}),

(doc6)-[:CONTAINS]->(sec032),
(doc6)-[:CONTAINS]->(sec033),
(doc6)-[:CONTAINS]->(sec034),
(doc6)-[:CONTAINS]->(sec035),
(doc6)-[:CONTAINS]->(sec036),
(doc6)-[:CONTAINS]->(sec037)

RETURN doc6;


// ============================================================================
// ITERATION 1 - SAMPLE MANAGEMENT
// ============================================================================

CREATE
(wi101:WorkItem {
work_item_id:'WI-101',
title:'Register Sample',
work_item_type:'User Story',
state:'Done',
priority:'High',
description:'As a laboratory technician,
I want to register a newly received sample within the Laboratory Information Management System,
So that the sample can be tracked throughout the testing lifecycle and associated with the correct patient and test order information.',
acceptance_criteria:'1. Users can register a sample using a unique sample identifier.
2. Patient and specimen information must be captured during registration.
3. Registered samples must be persisted in the system.
4. The system must prevent duplicate sample registration using the same sample identifier.
5. A successfully registered sample shall be available for downstream accessioning and testing workflows.',
embedding_vector:[]
}),

(wi102:WorkItem {
work_item_id:'WI-102',
title:'Validate Sample Metadata',
work_item_type:'User Story',
state:'Done',
priority:'High',
description:'As a laboratory technician,
I want sample metadata to be validated during registration,
So that incomplete, inconsistent, or invalid sample information does not enter laboratory workflows.',
acceptance_criteria:'1. Sample type must be provided.
2. Collection date and time must be provided.
3. Patient identifier must be provided.
4. Invalid sample types must be rejected.
5. Validation errors must be displayed to the user with clear guidance.',
embedding_vector:[]
}),

(wi103:WorkItem {
work_item_id:'WI-103',
title:'Assign Sample To Laboratory',
work_item_type:'User Story',
state:'Done',
priority:'Medium',
description:'As a laboratory coordinator,
I want registered samples to be assigned to the appropriate laboratory department,
So that testing activities are routed to the correct processing team.',
acceptance_criteria:'1. Users can assign a sample to a laboratory department.
2. Assignment must be persisted in the system.
3. The current laboratory assignment must be visible when viewing the sample.
4. Samples assigned to one department may be reassigned when required.
5. Assignment history must be retained for audit purposes.',
embedding_vector:[]
}),

(wi104:WorkItem {
work_item_id:'WI-104',
title:'Handle Registration Exceptions',
work_item_type:'User Story',
state:'Done',
priority:'Medium',
description:'As a laboratory technician,
I want registration failures and validation exceptions to be handled consistently,
So that users receive meaningful feedback and operational issues can be investigated.',
acceptance_criteria:'1. Validation failures must return user-friendly error messages.
2. Unexpected registration errors must be logged.
3. Failed registrations must not create partial sample records.
4. Error details must be available for operational troubleshooting.
5. Registration workflows must remain available after exception handling.',
embedding_vector:[]
}),

(wi105:WorkItem {
work_item_id:'WI-105',
title:'Manage Test Orders',
work_item_type:'User Story',
state:'Done',
priority:'High',
description:'As a laboratory technician,
I want to create and manage test orders associated with registered samples,
So that requested laboratory testing can be tracked and executed accurately.',
acceptance_criteria:'1. Users can create a test order for a registered sample.
2. Multiple tests may be associated with a single test order.
3. Test order status must be tracked throughout its lifecycle.
4. Users can view test order details and associated samples.
5. Changes to test orders must be persisted and auditable.',
embedding_vector:[]
}),

// ============================================================================
// ITERATION 2 - RESULT PROCESSING
// ============================================================================

(wi106:WorkItem {
work_item_id:'WI-106',
title:'Enter Test Results',
work_item_type:'User Story',
state:'Done',
priority:'High',
description:'As a laboratory analyst,
I want to enter laboratory test results into the system,
So that completed testing outcomes can be recorded, reviewed, and made available for clinical reporting workflows.',
acceptance_criteria:'1. Users can enter results for a completed laboratory test.
2. Results must be associated with the correct sample and test order.
3. Entered results must be persisted in the system.
4. Users must be able to review previously entered results.
5. Result entry activity must be auditable.',
embedding_vector:[]
}),

(wi107:WorkItem {
work_item_id:'WI-107',
title:'Validate Test Results',
work_item_type:'User Story',
state:'Done',
priority:'High',
description:'As a laboratory analyst,
I want entered test results to be validated before approval,
So that incomplete, inconsistent, or clinically invalid results do not proceed to reporting workflows.',
acceptance_criteria:'1. Mandatory result values must be validated before approval.
2. Results outside configured laboratory ranges must be flagged.
3. Incomplete result records must be rejected.
4. Validation failures must display meaningful error messages.
5. Only validated results may proceed to approval workflows.',
embedding_vector:[]
}),

(wi108:WorkItem {
work_item_id:'WI-108',
title:'Approve Test Results',
work_item_type:'User Story',
state:'Done',
priority:'High',
description:'As an authorized laboratory supervisor,
I want to review and approve validated test results,
So that only verified laboratory findings are released to downstream reporting systems.',
acceptance_criteria:'1. Only authorized users may approve test results.
2. Results must pass validation before approval is permitted.
3. Approved results must record approver identity and timestamp.
4. Approved results must become available for release workflows.
5. Approval actions must be captured in the audit trail.',
embedding_vector:[]
}),

(wi109:WorkItem {
work_item_id:'WI-109',
title:'Release Approved Results',
work_item_type:'User Story',
state:'Done',
priority:'High',
description:'As a laboratory supervisor,
I want approved test results to be released to downstream consumers,
So that clinicians and external systems can access finalized laboratory reports.',
acceptance_criteria:'1. Only approved results may be released.
2. Released results must generate a report artifact.
3. Released reports must be transmitted to configured downstream systems.
4. Stakeholders must be notified when results are released.
5. Release activities must be recorded for audit and compliance purposes.',
embedding_vector:[]
}),

// ============================================================================
// ITERATION 3 - SECURITY & GOVERNANCE
// ============================================================================

(wi110:WorkItem {
work_item_id:'WI-110',
title:'Implement User Authentication',
work_item_type:'User Story',
state:'Done',
priority:'High',
description:'As a laboratory user,
I want to authenticate using my enterprise credentials,
So that only authorized users can access laboratory workflows and patient-related information.',
acceptance_criteria:'1. Users must authenticate using a valid username and password.
2. Invalid credentials must prevent system access.
3. Successful authentication must establish an authenticated user session.
4. Authentication failures must return user-friendly error messages.
5. Authentication events must be recorded for audit purposes.',
embedding_vector:[]
}),

(wi111:WorkItem {
work_item_id:'WI-111',
title:'Implement Role-Based Access Control',
work_item_type:'User Story',
state:'Done',
priority:'High',
description:'As a laboratory administrator,
I want system functionality to be controlled through role-based permissions,
So that users can only access actions and data appropriate to their responsibilities.',
acceptance_criteria:'1. User roles must be associated with authenticated users.
2. Protected operations must verify user permissions before execution.
3. Unauthorized users must be prevented from accessing restricted functionality.
4. Authorization failures must be logged for security auditing.
5. Approval workflows must require appropriate supervisory permissions.',
embedding_vector:[]
}),

(wi112:WorkItem {
work_item_id:'WI-112',
title:'Implement Multi-Factor Authentication',
work_item_type:'User Story',
state:'Done',
priority:'Medium',
description:'As a laboratory user,
I want to complete a secondary authentication challenge after credential verification,
So that unauthorized access resulting from compromised credentials is reduced.',
acceptance_criteria:'1. A multi-factor authentication challenge must be generated after successful username and password validation.
2. Users must successfully complete the challenge before access is granted.
3. Invalid challenge responses must prevent authentication.
4. Expired challenges must be rejected.
5. Successful and failed MFA events must be recorded for audit purposes.',
embedding_vector:[]
}),

(wi113:WorkItem {
work_item_id:'WI-113',
title:'Implement Audit Logging',
work_item_type:'User Story',
state:'Done',
priority:'Medium',
description:'As a compliance officer,
I want critical business and security activities to be recorded in an audit log,
So that laboratory operations remain traceable and compliant with regulatory requirements.',
acceptance_criteria:'1. User authentication events must be recorded in the audit log.
2. Result approval activities must be recorded in the audit log.
3. Result release activities must be recorded in the audit log.
4. Audit records must include user identity, event type, and timestamp.
5. Audit information must be retrievable for compliance and investigation purposes.',
embedding_vector:[]
})

RETURN count(*) AS created_work_items;



// ============================================================================
// BUGS
// ============================================================================

CREATE

(bug201:Bug {
bug_id:'BUG-201',
title:'Duplicate Sample Registration Allowed',
state:'Closed',
priority:'High',
description:'Users reported that the same sample could be registered multiple times using an identical sample identifier.
Duplicate registrations resulted in multiple laboratory workflows being created for the same physical specimen, causing confusion during testing and reporting activities.',
root_cause:'Sample registration logic persisted new sample records without verifying whether the supplied sample identifier already existed within the system.',
resolution:'Added duplicate sample identifier validation during registration and prevented persistence of records when an existing sample identifier is detected.',
embedding_vector:[]
}),

(bug202:Bug {
bug_id:'BUG-202',
title:'Invalid Sample Type Accepted',
state:'Closed',
priority:'High',
description:'The system accepted unsupported and invalid sample types during sample registration.
Invalid sample types entered downstream laboratory workflows and caused operational processing errors.',
root_cause:'Sample metadata validation did not verify submitted sample types against the approved laboratory sample type catalog.',
resolution:'Implemented sample type validation using the approved laboratory sample type reference list and rejected unsupported values.',
embedding_vector:[]
}),

(bug203:Bug {
bug_id:'BUG-203',
title:'Sample Assigned To Wrong Department',
state:'Closed',
priority:'Medium',
description:'Samples were occasionally routed to incorrect laboratory departments during assignment, resulting in testing delays and manual intervention.',
root_cause:'Laboratory assignment logic incorrectly mapped certain sample categories to destination departments due to configuration and routing rule defects.',
resolution:'Corrected department routing rules and added validation checks to ensure assignments align with configured laboratory ownership rules.',
embedding_vector:[]
}),

(bug301:Bug {
bug_id:'BUG-301',
title:'Missing Result Validation Checks',
state:'Closed',
priority:'Critical',
description:'Users were able to progress test results through approval workflows despite mandatory validation checks not being completed.
This created risk of releasing incomplete or clinically invalid results.',
root_cause:'Validation workflow did not enforce required result completeness and range verification checks prior to approval eligibility.',
resolution:'Implemented mandatory validation enforcement and blocked approval of results that fail validation requirements.',
embedding_vector:[]
}),

(bug302:Bug {
bug_id:'BUG-302',
title:'Unauthorized Result Approval',
state:'Closed',
priority:'Critical',
description:'Users without supervisory privileges were able to approve laboratory results under specific workflow conditions.
This violated laboratory authorization controls and compliance requirements.',
root_cause:'Approval workflow failed to consistently verify user permissions before executing approval operations.',
resolution:'Added authorization checks to approval workflows and enforced role-based access verification before result approval.',
embedding_vector:[]
}),

(bug303:Bug {
bug_id:'BUG-303',
title:'Duplicate Report Distribution',
state:'Closed',
priority:'Medium',
description:'Released laboratory reports were occasionally distributed multiple times to downstream notification and integration channels.
Duplicate notifications caused confusion among report recipients and support teams.',
root_cause:'Result release processing lacked idempotency protections and duplicate notification events could be generated during retry scenarios.',
resolution:'Implemented duplicate distribution detection and idempotent release processing controls for report publication workflows.',
embedding_vector:[]
}),

(bug401:Bug {
bug_id:'BUG-401',
title:'MFA Challenge Not Enforced',
state:'Closed',
priority:'Critical',
description:'Users could obtain authenticated access without successfully completing the required multi-factor authentication challenge.
This represented a significant security control failure.',
root_cause:'Authentication workflow issued user sessions before verifying successful completion of the MFA challenge process.',
resolution:'Updated authentication workflows to require successful MFA challenge verification before session establishment and token issuance.',
embedding_vector:[]
}),

(bug402:Bug {
bug_id:'BUG-402',
title:'Audit Records Missing Approval Events',
state:'Closed',
priority:'High',
description:'Certain result approval activities were not recorded in the enterprise audit log.
Missing audit records reduced operational traceability and created compliance reporting gaps.',
root_cause:'Approval workflow execution path bypassed audit event generation under specific approval scenarios.',
resolution:'Added mandatory audit event generation for all approval operations and introduced validation checks to verify audit record creation.',
embedding_vector:[]
})

RETURN count(*) AS created_bugs;


// ============================================================================
// ITERATIONS
// ============================================================================

CREATE

(iter1:Iteration {
iteration_id:'ITER-001',
name:'Sprint 1 - Sample Management',
start_date:datetime('2026-01-06T09:00:00Z'),
end_date:datetime('2026-01-19T18:00:00Z'),
state:'Closed',
url:'https://dev.azure.com/lims/iterations/iter-001'
}),

(iter2:Iteration {
iteration_id:'ITER-002',
name:'Sprint 2 - Result Processing',
start_date:datetime('2026-01-20T09:00:00Z'),
end_date:datetime('2026-02-02T18:00:00Z'),
state:'Closed',
url:'https://dev.azure.com/lims/iterations/iter-002'
}),

(iter3:Iteration {
iteration_id:'ITER-003',
name:'Sprint 3 - Security & Governance',
start_date:datetime('2026-02-03T09:00:00Z'),
end_date:datetime('2026-02-16T18:00:00Z'),
state:'Closed',
url:'https://dev.azure.com/lims/iterations/iter-003'
})

RETURN iter1, iter2, iter3;

UNWIND [

['ITER-001','WI-101'],
['ITER-001','WI-102'],
['ITER-001','WI-103'],
['ITER-001','WI-104'],
['ITER-001','WI-105'],

['ITER-002','WI-106'],
['ITER-002','WI-107'],
['ITER-002','WI-108'],
['ITER-002','WI-109'],

['ITER-003','WI-110'],
['ITER-003','WI-111'],
['ITER-003','WI-112'],
['ITER-003','WI-113'],

['ITER-001','BUG-201'],
['ITER-001','BUG-202'],
['ITER-001','BUG-203'],

['ITER-002','BUG-301'],
['ITER-002','BUG-302'],
['ITER-002','BUG-303'],

['ITER-003','BUG-401'],
['ITER-003','BUG-402']

] AS row

MATCH (iter:Iteration {iteration_id: row[0]})

MATCH (item)
WHERE
    (item:WorkItem AND item.work_item_id = row[1])
    OR
    (item:Bug AND item.bug_id = row[1])

MERGE (iter)-[:CONTAINS]->(item)

RETURN count(*) AS relationships_created;


// ============================================================================
// CONNECTION BETWEEN DOCS & WORK-ITEMS & BUGS
// ============================================================================


UNWIND [

['WI-101','DOC001_SEC01',0.94],
['WI-101','DOC003_SEC01',0.82],

['WI-102','DOC003_SEC02',0.93],
['WI-102','DOC001_SEC02',0.85],

['WI-103','DOC003_SEC03',0.92],

['WI-104','DOC003_SEC04',0.91],

['WI-105','DOC001_SEC03',0.89],

['WI-106','DOC004_SEC01',0.94],
['WI-106','DOC001_SEC04',0.83],

['WI-107','DOC004_SEC02',0.94],
['WI-107','DOC001_SEC05',0.88],

['WI-108','DOC004_SEC03',0.95],
['WI-108','DOC001_SEC06',0.84],
['WI-108','DOC006_SEC02',0.73],

['WI-109','DOC004_SEC04',0.95],
['WI-109','DOC001_SEC07',0.86],

['WI-110','DOC001_SEC08',0.94],
['WI-110','DOC006_SEC01',0.88],
['WI-110','DOC002_SEC04',0.79],

['WI-111','DOC001_SEC09',0.94],
['WI-111','DOC006_SEC02',0.89],
['WI-111','DOC002_SEC04',0.82],

['WI-112','DOC006_SEC03',0.95],
['WI-112','DOC001_SEC08',0.76],

['WI-113','DOC006_SEC04',0.95],
['WI-113','DOC001_SEC10',0.87]

] AS row

MATCH (wi:WorkItem {work_item_id: row[0]})
MATCH (sec:DocumentSection {section_id: row[1]})

MERGE (wi)-[r:REFERENCES]->(sec)

SET r.similarity_score = row[2]

RETURN count(*) AS work_item_refs_created;

// ============================================================================
// BUGS
// ============================================================================

UNWIND [

['BUG-201','DOC001_SEC01',0.91],
['BUG-201','DOC003_SEC02',0.84],

['BUG-202','DOC003_SEC02',0.94],

['BUG-203','DOC003_SEC03',0.93],

['BUG-301','DOC004_SEC02',0.94],
['BUG-301','DOC001_SEC05',0.87],

['BUG-302','DOC004_SEC03',0.95],
['BUG-302','DOC006_SEC02',0.83],

['BUG-303','DOC004_SEC04',0.94],

['BUG-401','DOC006_SEC03',0.95],

['BUG-402','DOC006_SEC04',0.95],
['BUG-402','DOC001_SEC10',0.89]

] AS row

MATCH (bug:Bug {bug_id: row[0]})
MATCH (sec:DocumentSection {section_id: row[1]})

MERGE (bug)-[r:REFERENCES]->(sec)

SET r.similarity_score = row[2]

RETURN count(*) AS bug_refs_created;


// ============================================================================
// REPO & FOLDERS
// ============================================================================


CREATE
(repo1:Repository {
    repo_id:'repo-001',
    name:'lims-platform',
    url:'https://dev.azure.com/lims/project/_git/lims-platform',
    platform:'AzureDevOps',
    default_branch:'main'
})
RETURN repo1;



CREATE

(folder001:Folder {
    folder_id:'folder-001',
    name:'src',
    path:'/src'
}),

(folder002:Folder {
    folder_id:'folder-002',
    name:'api',
    path:'/src/api'
}),

(folder003:Folder {
    folder_id:'folder-003',
    name:'controllers',
    path:'/src/api/controllers'
}),

(folder004:Folder {
    folder_id:'folder-004',
    name:'services',
    path:'/src/services'
}),

(folder005:Folder {
    folder_id:'folder-005',
    name:'security',
    path:'/src/security'
}),

(folder006:Folder {
    folder_id:'folder-006',
    name:'integrations',
    path:'/src/integrations'
}),

(folder007:Folder {
    folder_id:'folder-007',
    name:'persistence',
    path:'/src/persistence'
}),

(folder008:Folder {
    folder_id:'folder-008',
    name:'notifications',
    path:'/src/notifications'
}),

(folder009:Folder {
    folder_id:'folder-009',
    name:'tests',
    path:'/tests'
}),

(folder010:Folder {
    folder_id:'folder-010',
    name:'deployment',
    path:'/deployment'
})

RETURN count(*);



CREATE

// ============================================================================
// FILES
// ============================================================================

(file001:File {file_id:'file-001', name:'SampleController.cs', path:'/src/api/controllers/SampleController.cs', language:'C#'}),
(file002:File {file_id:'file-002', name:'ResultController.cs', path:'/src/api/controllers/ResultController.cs', language:'C#'}),
(file003:File {file_id:'file-003', name:'AuthController.cs', path:'/src/api/controllers/AuthController.cs', language:'C#'}),
(file004:File {file_id:'file-004', name:'ReportController.cs', path:'/src/api/controllers/ReportController.cs', language:'C#'}),

(file005:File {file_id:'file-005', name:'SampleService.cs', path:'/src/services/SampleService.cs', language:'C#'}),
(file006:File {file_id:'file-006', name:'TestOrderService.cs', path:'/src/services/TestOrderService.cs', language:'C#'}),
(file007:File {file_id:'file-007', name:'ResultService.cs', path:'/src/services/ResultService.cs', language:'C#'}),
(file008:File {file_id:'file-008', name:'ReportService.cs', path:'/src/services/ReportService.cs', language:'C#'}),
(file009:File {file_id:'file-009', name:'AuditService.cs', path:'/src/services/AuditService.cs', language:'C#'}),

(file010:File {file_id:'file-010', name:'AuthService.cs', path:'/src/security/AuthService.cs', language:'C#'}),
(file011:File {file_id:'file-011', name:'AuthorizationService.cs', path:'/src/security/AuthorizationService.cs', language:'C#'}),
(file012:File {file_id:'file-012', name:'MFAService.cs', path:'/src/security/MFAService.cs', language:'C#'}),

(file013:File {file_id:'file-013', name:'EhrIntegrationService.cs', path:'/src/integrations/EhrIntegrationService.cs', language:'C#'}),
(file014:File {file_id:'file-014', name:'InstrumentIntegrationService.cs', path:'/src/integrations/InstrumentIntegrationService.cs', language:'C#'}),

(file015:File {file_id:'file-015', name:'SampleRepository.cs', path:'/src/persistence/SampleRepository.cs', language:'C#'}),
(file016:File {file_id:'file-016', name:'ResultRepository.cs', path:'/src/persistence/ResultRepository.cs', language:'C#'}),

(file017:File {file_id:'file-017', name:'TestOrderRepository.cs', path:'/src/persistence/TestOrderRepository.cs', language:'C#'}),
(file018:File {file_id:'file-018', name:'UserRepository.cs', path:'/src/persistence/UserRepository.cs', language:'C#'}),
(file019:File {file_id:'file-019', name:'AuditRepository.cs', path:'/src/persistence/AuditRepository.cs', language:'C#'}),

(file020:File {file_id:'file-020', name:'NotificationService.cs', path:'/src/notifications/NotificationService.cs', language:'C#'}),

// ============================================================================
// CLASSES
// ============================================================================

(class001:Class {class_id:'class-001', name:'SampleController', namespace:'LIMS.Api.Controllers', fully_qualified_name:'LIMS.Api.Controllers.SampleController', start_line:1, end_line:120}),
(class002:Class {class_id:'class-002', name:'ResultController', namespace:'LIMS.Api.Controllers', fully_qualified_name:'LIMS.Api.Controllers.ResultController', start_line:1, end_line:140}),
(class003:Class {class_id:'class-003', name:'AuthController', namespace:'LIMS.Api.Controllers', fully_qualified_name:'LIMS.Api.Controllers.AuthController', start_line:1, end_line:90}),
(class004:Class {class_id:'class-004', name:'ReportController', namespace:'LIMS.Api.Controllers', fully_qualified_name:'LIMS.Api.Controllers.ReportController', start_line:1, end_line:80}),

(class005:Class {class_id:'class-005', name:'SampleService', namespace:'LIMS.Services', fully_qualified_name:'LIMS.Services.SampleService', start_line:1, end_line:220}),
(class006:Class {class_id:'class-006', name:'TestOrderService', namespace:'LIMS.Services', fully_qualified_name:'LIMS.Services.TestOrderService', start_line:1, end_line:180}),
(class007:Class {class_id:'class-007', name:'ResultService', namespace:'LIMS.Services', fully_qualified_name:'LIMS.Services.ResultService', start_line:1, end_line:240}),
(class008:Class {class_id:'class-008', name:'ReportService', namespace:'LIMS.Services', fully_qualified_name:'LIMS.Services.ReportService', start_line:1, end_line:120}),
(class009:Class {class_id:'class-009', name:'AuditService', namespace:'LIMS.Services', fully_qualified_name:'LIMS.Services.AuditService', start_line:1, end_line:150}),

(class010:Class {class_id:'class-010', name:'AuthService', namespace:'LIMS.Security', fully_qualified_name:'LIMS.Security.AuthService', start_line:1, end_line:180}),
(class011:Class {class_id:'class-011', name:'AuthorizationService', namespace:'LIMS.Security', fully_qualified_name:'LIMS.Security.AuthorizationService', start_line:1, end_line:150}),
(class012:Class {class_id:'class-012', name:'MFAService', namespace:'LIMS.Security', fully_qualified_name:'LIMS.Security.MFAService', start_line:1, end_line:120}),

(class013:Class {class_id:'class-013', name:'EhrIntegrationService', namespace:'LIMS.Integrations', fully_qualified_name:'LIMS.Integrations.EhrIntegrationService', start_line:1, end_line:140}),
(class014:Class {class_id:'class-014', name:'InstrumentIntegrationService', namespace:'LIMS.Integrations', fully_qualified_name:'LIMS.Integrations.InstrumentIntegrationService', start_line:1, end_line:140}),

(class015:Class {class_id:'class-015', name:'SampleRepository', namespace:'LIMS.Persistence', fully_qualified_name:'LIMS.Persistence.SampleRepository', start_line:1, end_line:110}),
(class016:Class {class_id:'class-016', name:'ResultRepository', namespace:'LIMS.Persistence', fully_qualified_name:'LIMS.Persistence.ResultRepository', start_line:1, end_line:120}),
(class017:Class {class_id:'class-017', name:'TestOrderRepository', namespace:'LIMS.Persistence', fully_qualified_name:'LIMS.Persistence.TestOrderRepository', start_line:1, end_line:100}),
(class018:Class {class_id:'class-018', name:'UserRepository', namespace:'LIMS.Persistence', fully_qualified_name:'LIMS.Persistence.UserRepository', start_line:1, end_line:100}),
(class019:Class {class_id:'class-019', name:'AuditRepository', namespace:'LIMS.Persistence', fully_qualified_name:'LIMS.Persistence.AuditRepository', start_line:1, end_line:100}),

(class020:Class {class_id:'class-020', name:'NotificationService', namespace:'LIMS.Notifications', fully_qualified_name:'LIMS.Notifications.NotificationService', start_line:1, end_line:120})

RETURN count(*);

// ============================================================================
// Folders to Files
// ============================================================================


UNWIND [

['folder-003','file-001'],
['folder-003','file-002'],
['folder-003','file-003'],
['folder-003','file-004'],

['folder-004','file-005'],
['folder-004','file-006'],
['folder-004','file-007'],
['folder-004','file-008'],
['folder-004','file-009'],

['folder-005','file-010'],
['folder-005','file-011'],
['folder-005','file-012'],

['folder-006','file-013'],
['folder-006','file-014'],

['folder-007','file-015'],
['folder-007','file-016'],
['folder-007','file-017'],
['folder-007','file-018'],
['folder-007','file-019'],

['folder-008','file-020']

] AS row

MATCH (folder:Folder {folder_id: row[0]})
MATCH (file:File {file_id: row[1]})

MERGE (folder)-[:CONTAINS]->(file)

RETURN count(*) AS relationships_created;

UNWIND [

['file-001','class-001'],
['file-002','class-002'],
['file-003','class-003'],
['file-004','class-004'],

['file-005','class-005'],
['file-006','class-006'],
['file-007','class-007'],
['file-008','class-008'],
['file-009','class-009'],

['file-010','class-010'],
['file-011','class-011'],
['file-012','class-012'],

['file-013','class-013'],
['file-014','class-014'],

['file-015','class-015'],
['file-016','class-016'],
['file-017','class-017'],
['file-018','class-018'],
['file-019','class-019'],

['file-020','class-020']

] AS row

MATCH (file:File {file_id: row[0]})
MATCH (class:Class {class_id: row[1]})

MERGE (file)-[:CONTAINS]->(class)

RETURN count(*) AS relationships_created;

// ============================================================================
// Methods
// ============================================================================

CREATE

// ============================================================================
// SampleController
// ============================================================================

(method001:Method {method_id:'method-001',name:'RegisterSample',signature:'RegisterSample(RegisterSampleRequest request)',return_type:'SampleDto',access_modifier:'public',is_static:false,start_line:10,end_line:25}),
(method002:Method {method_id:'method-002',name:'GetSample',signature:'GetSample(string accessionNumber)',return_type:'SampleDto',access_modifier:'public',is_static:false,start_line:27,end_line:38}),
(method003:Method {method_id:'method-003',name:'AssignLaboratory',signature:'AssignLaboratory(string accessionNumber)',return_type:'void',access_modifier:'public',is_static:false,start_line:40,end_line:55}),

// ============================================================================
// ResultController
// ============================================================================

(method004:Method {method_id:'method-004',name:'EnterResults',signature:'EnterResults(ResultDto result)',return_type:'void',access_modifier:'public',is_static:false,start_line:10,end_line:25}),
(method005:Method {method_id:'method-005',name:'ValidateResults',signature:'ValidateResults(string resultId)',return_type:'ValidationResult',access_modifier:'public',is_static:false,start_line:27,end_line:42}),
(method006:Method {method_id:'method-006',name:'ApproveResults',signature:'ApproveResults(string resultId)',return_type:'void',access_modifier:'public',is_static:false,start_line:44,end_line:60}),
(method007:Method {method_id:'method-007',name:'ReleaseResults',signature:'ReleaseResults(string resultId)',return_type:'void',access_modifier:'public',is_static:false,start_line:62,end_line:78}),

// ============================================================================
// AuthController
// ============================================================================

(method008:Method {method_id:'method-008',name:'Login',signature:'Login(LoginRequest request)',return_type:'TokenDto',access_modifier:'public',is_static:false,start_line:10,end_line:30}),
(method009:Method {method_id:'method-009',name:'Logout',signature:'Logout()',return_type:'void',access_modifier:'public',is_static:false,start_line:32,end_line:40}),
(method010:Method {method_id:'method-010',name:'VerifyMfa',signature:'VerifyMfa(string challengeId,string code)',return_type:'bool',access_modifier:'public',is_static:false,start_line:42,end_line:60}),

// ============================================================================
// ReportController
// ============================================================================

(method011:Method {method_id:'method-011',name:'GenerateReport',signature:'GenerateReport(string resultId)',return_type:'ReportDto',access_modifier:'public',is_static:false,start_line:10,end_line:30}),
(method012:Method {method_id:'method-012',name:'GetReport',signature:'GetReport(string reportId)',return_type:'ReportDto',access_modifier:'public',is_static:false,start_line:32,end_line:45}),

// ============================================================================
// SampleService
// ============================================================================

(method013:Method {method_id:'method-013',name:'RegisterSampleService',signature:'RegisterSampleService()',return_type:'Sample',access_modifier:'public',is_static:false,start_line:10,end_line:40}),
(method014:Method {method_id:'method-014',name:'ValidateSampleMetadata',signature:'ValidateSampleMetadata()',return_type:'bool',access_modifier:'public',is_static:false,start_line:42,end_line:70}),
(method015:Method {method_id:'method-015',name:'AssignLaboratoryService',signature:'AssignLaboratoryService()',return_type:'void',access_modifier:'public',is_static:false,start_line:72,end_line:100}),
(method016:Method {method_id:'method-016',name:'HandleRegistrationException',signature:'HandleRegistrationException()',return_type:'void',access_modifier:'public',is_static:false,start_line:102,end_line:130}),

// ============================================================================
// TestOrderService
// ============================================================================

(method017:Method {method_id:'method-017',name:'CreateTestOrder',signature:'CreateTestOrder()',return_type:'TestOrder',access_modifier:'public',is_static:false,start_line:10,end_line:35}),
(method018:Method {method_id:'method-018',name:'UpdateTestOrderStatus',signature:'UpdateTestOrderStatus()',return_type:'void',access_modifier:'public',is_static:false,start_line:37,end_line:55}),
(method019:Method {method_id:'method-019',name:'GetTestOrder',signature:'GetTestOrder()',return_type:'TestOrder',access_modifier:'public',is_static:false,start_line:57,end_line:70}),

// ============================================================================
// ResultService
// ============================================================================

(method020:Method {method_id:'method-020',name:'EnterResultsService',signature:'EnterResultsService()',return_type:'void',access_modifier:'public',is_static:false,start_line:10,end_line:35}),
(method021:Method {method_id:'method-021',name:'ValidateResultsService',signature:'ValidateResultsService()',return_type:'bool',access_modifier:'public',is_static:false,start_line:37,end_line:65}),
(method022:Method {method_id:'method-022',name:'ApproveResultsService',signature:'ApproveResultsService()',return_type:'void',access_modifier:'public',is_static:false,start_line:67,end_line:95}),
(method023:Method {method_id:'method-023',name:'ReleaseResultsService',signature:'ReleaseResultsService()',return_type:'void',access_modifier:'public',is_static:false,start_line:97,end_line:125}),

// ============================================================================
// Security
// ============================================================================

(method024:Method {method_id:'method-024',name:'AuthenticateUser',signature:'AuthenticateUser()',return_type:'User',access_modifier:'public',is_static:false,start_line:10,end_line:35}),
(method025:Method {method_id:'method-025',name:'IssueToken',signature:'IssueToken()',return_type:'string',access_modifier:'public',is_static:false,start_line:37,end_line:55}),
(method026:Method {method_id:'method-026',name:'ValidateToken',signature:'ValidateToken()',return_type:'bool',access_modifier:'public',is_static:false,start_line:57,end_line:75}),

(method027:Method {method_id:'method-027',name:'AuthorizeUser',signature:'AuthorizeUser()',return_type:'bool',access_modifier:'public',is_static:false,start_line:10,end_line:35}),
(method028:Method {method_id:'method-028',name:'CheckPermission',signature:'CheckPermission()',return_type:'bool',access_modifier:'public',is_static:false,start_line:37,end_line:60}),

(method029:Method {method_id:'method-029',name:'GenerateChallenge',signature:'GenerateChallenge()',return_type:'string',access_modifier:'public',is_static:false,start_line:10,end_line:30}),
(method030:Method {method_id:'method-030',name:'VerifyChallenge',signature:'VerifyChallenge()',return_type:'bool',access_modifier:'public',is_static:false,start_line:32,end_line:50}),

// ============================================================================
// Audit & Notification
// ============================================================================

(method031:Method {method_id:'method-031',name:'WriteAuditEvent',signature:'WriteAuditEvent()',return_type:'void',access_modifier:'public',is_static:false,start_line:10,end_line:35}),
(method032:Method {method_id:'method-032',name:'GetAuditHistory',signature:'GetAuditHistory()',return_type:'AuditRecord[]',access_modifier:'public',is_static:false,start_line:37,end_line:55}),

(method033:Method {method_id:'method-033',name:'SendEmailNotification',signature:'SendEmailNotification()',return_type:'void',access_modifier:'public',is_static:false,start_line:10,end_line:35}),
(method034:Method {method_id:'method-034',name:'SendResultNotification',signature:'SendResultNotification()',return_type:'void',access_modifier:'public',is_static:false,start_line:37,end_line:55}),

// ============================================================================
// Repositories
// ============================================================================

(method035:Method {method_id:'method-035',name:'SaveSample',signature:'SaveSample()',return_type:'void',access_modifier:'public',is_static:false,start_line:10,end_line:30}),
(method036:Method {method_id:'method-036',name:'GetSampleById',signature:'GetSampleById()',return_type:'Sample',access_modifier:'public',is_static:false,start_line:32,end_line:50}),

(method037:Method {method_id:'method-037',name:'SaveResult',signature:'SaveResult()',return_type:'void',access_modifier:'public',is_static:false,start_line:10,end_line:30}),
(method038:Method {method_id:'method-038',name:'GetPendingResults',signature:'GetPendingResults()',return_type:'Result[]',access_modifier:'public',is_static:false,start_line:32,end_line:50}),

(method039:Method {method_id:'method-039',name:'SaveAuditRecord',signature:'SaveAuditRecord()',return_type:'void',access_modifier:'public',is_static:false,start_line:10,end_line:25}),

// ============================================================================
// Integrations
// ============================================================================

(method040:Method {method_id:'method-040',name:'PublishReportToEhr',signature:'PublishReportToEhr()',return_type:'void',access_modifier:'public',is_static:false,start_line:10,end_line:35}),
(method041:Method {method_id:'method-041',name:'ImportInstrumentResults',signature:'ImportInstrumentResults()',return_type:'Result[]',access_modifier:'public',is_static:false,start_line:10,end_line:40})

RETURN count(*);

UNWIND [

['class-001','method-001'],
['class-001','method-002'],
['class-001','method-003'],

['class-002','method-004'],
['class-002','method-005'],
['class-002','method-006'],
['class-002','method-007'],

['class-003','method-008'],
['class-003','method-009'],
['class-003','method-010'],

['class-004','method-011'],
['class-004','method-012'],

['class-005','method-013'],
['class-005','method-014'],
['class-005','method-015'],
['class-005','method-016'],

['class-006','method-017'],
['class-006','method-018'],
['class-006','method-019'],

['class-007','method-020'],
['class-007','method-021'],
['class-007','method-022'],
['class-007','method-023'],

['class-010','method-024'],
['class-010','method-025'],
['class-010','method-026'],

['class-011','method-027'],
['class-011','method-028'],

['class-012','method-029'],
['class-012','method-030'],

['class-009','method-031'],
['class-009','method-032'],

['class-020','method-033'],
['class-020','method-034'],

['class-015','method-035'],
['class-015','method-036'],

['class-016','method-037'],
['class-016','method-038'],

['class-019','method-039'],

['class-013','method-040'],

['class-014','method-041']

] AS row

MATCH (c:Class {class_id: row[0]})
MATCH (m:Method {method_id: row[1]})

MERGE (c)-[:CONTAINS]->(m)

RETURN count(*) AS relationships_created;


UNWIND [

/* Sample Registration */

['method-001','method-013'],
['method-013','method-014'],
['method-013','method-035'],
['method-013','method-031'],

['method-003','method-015'],

['method-015','method-035'],

['method-016','method-031'],

/* Test Orders */

['method-017','method-035'],

/* Result Processing */

['method-004','method-020'],

['method-020','method-037'],

['method-005','method-021'],

['method-021','method-031'],

['method-006','method-022'],

['method-022','method-027'],
['method-022','method-031'],

['method-007','method-023'],

['method-023','method-034'],
['method-023','method-040'],

/* Security */

['method-024','method-029'],
['method-024','method-030'],
['method-024','method-025'],

/* Auditing */

['method-031','method-039'],

/* Integration */

['method-040','method-033'],

['method-041','method-020']

] AS row

MATCH (caller:Method {method_id: row[0]})
MATCH (callee:Method {method_id: row[1]})

MERGE (caller)-[:CALLS]->(callee)

RETURN count(*) AS relationships_created;

// ============================================================================
// Identifying Flows automatically
// ============================================================================

MATCH (start:Method)
WHERE NOT EXISTS {
    MATCH (:Method)-[:CALLS]->(start)
}

MATCH p = (start)-[:CALLS*]->(end:Method)

WHERE NOT EXISTS {
    MATCH (end)-[:CALLS]->(:Method)
}

WITH p, nodes(p) AS methods

WITH
    methods,

    [m IN methods | m.name] AS method_names,

    [m IN methods |
        head([
            (c:Class)-[:CONTAINS]->(m)
            | c.name + '.' + m.name + '()'
        ])
    ] AS qualified_methods

WITH
    methods,
    method_names,
    qualified_methods,

    reduce(
        flow_name = '',
        method_name IN method_names |
        CASE
            WHEN flow_name = ''
            THEN method_name
            ELSE flow_name + '-' + method_name
        END
    ) AS flow_name,

    reduce(
        flow_signature = '',
        qualified_method IN qualified_methods |
        CASE
            WHEN flow_signature = ''
            THEN qualified_method
            ELSE flow_signature + '|' + qualified_method
        END
    ) AS flow_signature

CREATE (f:Flow {
    flow_id: randomUUID(),

    name: flow_name,

    flow_signature: flow_signature,

    flow_sequence: qualified_methods,

    description:
        'Auto-generated from AST call graph analysis'
})

WITH f, qualified_methods

UNWIND qualified_methods AS qualified_method

MATCH (c:Class)-[:CONTAINS]->(m:Method)

WHERE
    c.name + '.' + m.name + '()'
    = qualified_method

MERGE (m)-[:PART_OF]->(f)

RETURN count(DISTINCT f) AS flows_created;

// ============================================================================
// DbTables
// ============================================================================


CREATE

(table001:DbTable {
    table_id:'table-001',
    name:'Sample',
    schema:'dbo',
    database_name:'LIMSDB'
}),

(table002:DbTable {
    table_id:'table-002',
    name:'TestOrder',
    schema:'dbo',
    database_name:'LIMSDB'
}),

(table003:DbTable {
    table_id:'table-003',
    name:'TestResult',
    schema:'dbo',
    database_name:'LIMSDB'
}),

(table004:DbTable {
    table_id:'table-004',
    name:'User',
    schema:'dbo',
    database_name:'LIMSDB'
}),

(table005:DbTable {
    table_id:'table-005',
    name:'Role',
    schema:'dbo',
    database_name:'LIMSDB'
}),

(table006:DbTable {
    table_id:'table-006',
    name:'UserRole',
    schema:'dbo',
    database_name:'LIMSDB'
}),

(table007:DbTable {
    table_id:'table-007',
    name:'AuditEvent',
    schema:'dbo',
    database_name:'LIMSDB'
}),

(table008:DbTable {
    table_id:'table-008',
    name:'Notification',
    schema:'dbo',
    database_name:'LIMSDB'
});

UNWIND [

['method-013','table-001'],
['method-015','table-001'],

['method-017','table-002'],

['method-020','table-003'],
['method-021','table-003'],
['method-022','table-003'],
['method-023','table-003'],

['method-024','table-004'],
['method-024','table-006'],

['method-027','table-005'],
['method-027','table-006'],

['method-031','table-007'],

['method-033','table-008'],
['method-034','table-008']

] AS row

MATCH (m:Method {method_id: row[0]})
MATCH (t:DbTable {table_id: row[1]})

MERGE (m)-[:ACCESSES]->(t)

RETURN count(*) AS relationships_created;


// ============================================================================
// Unit Tests
// ============================================================================


CREATE

(test001:UnitTest {
    test_id:'test-001',
    name:'ShouldRegisterSample',
    signature:'ShouldRegisterSample()',
    framework:'xUnit',
    test_category:'UNIT',
    start_line:10,
    end_line:30
}),

(test002:UnitTest {
    test_id:'test-002',
    name:'ShouldAssignLaboratory',
    signature:'ShouldAssignLaboratory()',
    framework:'xUnit',
    test_category:'UNIT',
    start_line:32,
    end_line:52
}),

(test003:UnitTest {
    test_id:'test-003',
    name:'ShouldCreateTestOrder',
    signature:'ShouldCreateTestOrder()',
    framework:'xUnit',
    test_category:'UNIT',
    start_line:54,
    end_line:74
}),

(test004:UnitTest {
    test_id:'test-004',
    name:'ShouldEnterResults',
    signature:'ShouldEnterResults()',
    framework:'xUnit',
    test_category:'UNIT',
    start_line:76,
    end_line:96
}),

(test005:UnitTest {
    test_id:'test-005',
    name:'ShouldValidateResults',
    signature:'ShouldValidateResults()',
    framework:'xUnit',
    test_category:'UNIT',
    start_line:98,
    end_line:118
}),

(test006:UnitTest {
    test_id:'test-006',
    name:'ShouldApproveResults',
    signature:'ShouldApproveResults()',
    framework:'xUnit',
    test_category:'UNIT',
    start_line:120,
    end_line:140
}),

(test007:UnitTest {
    test_id:'test-007',
    name:'ShouldReleaseResults',
    signature:'ShouldReleaseResults()',
    framework:'xUnit',
    test_category:'UNIT',
    start_line:142,
    end_line:162
}),

(test008:UnitTest {
    test_id:'test-008',
    name:'ShouldAuthenticateUser',
    signature:'ShouldAuthenticateUser()',
    framework:'xUnit',
    test_category:'UNIT',
    start_line:164,
    end_line:184
}),

(test009:UnitTest {
    test_id:'test-009',
    name:'ShouldAuthorizeUser',
    signature:'ShouldAuthorizeUser()',
    framework:'xUnit',
    test_category:'UNIT',
    start_line:186,
    end_line:206
}),

(test010:UnitTest {
    test_id:'test-010',
    name:'ShouldGenerateMfaChallenge',
    signature:'ShouldGenerateMfaChallenge()',
    framework:'xUnit',
    test_category:'UNIT',
    start_line:208,
    end_line:228
}),

(test011:UnitTest {
    test_id:'test-011',
    name:'ShouldVerifyMfaChallenge',
    signature:'ShouldVerifyMfaChallenge()',
    framework:'xUnit',
    test_category:'UNIT',
    start_line:230,
    end_line:250
}),

(test012:UnitTest {
    test_id:'test-012',
    name:'ShouldGenerateReport',
    signature:'ShouldGenerateReport()',
    framework:'xUnit',
    test_category:'UNIT',
    start_line:252,
    end_line:272
}),

(test013:UnitTest {
    test_id:'test-013',
    name:'ShouldPublishReportToEhr',
    signature:'ShouldPublishReportToEhr()',
    framework:'xUnit',
    test_category:'INTEGRATION',
    start_line:274,
    end_line:300
});

CREATE
(file021:File {
    file_id:'file-021',
    name:'LimsTests.cs',
    path:'/tests/LimsTests.cs',
    language:'C#'
});


MATCH (f:File {file_id:'file-021'})
MATCH (t:UnitTest)

MERGE (f)-[:CONTAINS]->(t)

RETURN count(*) AS relationships_created;

UNWIND [

['test-001','method-013'],
['test-002','method-015'],
['test-003','method-017'],
['test-004','method-020'],
['test-005','method-021'],
['test-006','method-022'],
['test-007','method-023'],
['test-008','method-024'],
['test-009','method-027'],
['test-010','method-029'],
['test-011','method-030'],
['test-012','method-011'],
['test-013','method-040']

] AS row

MATCH (t:UnitTest {test_id: row[0]})
MATCH (m:Method {method_id: row[1]})

MERGE (t)-[:TESTS]->(m)

RETURN count(*) AS relationships_created;

// ============================================================================
// FEATURE PRs
// ============================================================================

CREATE

(pr101:PullRequest {
pr_id:'PR-101',
title:'Register Sample',
description:'Implements sample registration workflow',
status:'Completed',
source_branch:'feature/register-sample',
target_branch:'main',
diff_summary:'Added sample registration endpoint, service validation and repository persistence',
url:'https://dev.azure.com/lims/pullrequest/101'
}),

(pr102:PullRequest {
pr_id:'PR-102',
title:'Validate Sample Metadata',
description:'Implements sample metadata validation',
status:'Completed',
source_branch:'feature/validate-sample-metadata',
target_branch:'main',
diff_summary:'Added metadata validation rules and validation service logic',
url:'https://dev.azure.com/lims/pullrequest/102'
}),

(pr103:PullRequest {
pr_id:'PR-103',
title:'Assign Sample To Laboratory',
description:'Implements laboratory assignment workflow',
status:'Completed',
source_branch:'feature/assign-sample-laboratory',
target_branch:'main',
diff_summary:'Added laboratory assignment logic and routing rules',
url:'https://dev.azure.com/lims/pullrequest/103'
}),

(pr104:PullRequest {
pr_id:'PR-104',
title:'Handle Registration Exceptions',
description:'Implements registration exception handling',
status:'Completed',
source_branch:'feature/registration-exception-handling',
target_branch:'main',
diff_summary:'Added registration error handling and audit logging',
url:'https://dev.azure.com/lims/pullrequest/104'
}),

(pr105:PullRequest {
pr_id:'PR-105',
title:'Manage Test Orders',
description:'Implements test order management',
status:'Completed',
source_branch:'feature/manage-test-orders',
target_branch:'main',
diff_summary:'Added test order creation and status management',
url:'https://dev.azure.com/lims/pullrequest/105'
}),

(pr106:PullRequest {
pr_id:'PR-106',
title:'Enter Test Results',
description:'Implements result entry workflow',
status:'Completed',
source_branch:'feature/enter-test-results',
target_branch:'main',
diff_summary:'Added result entry API and persistence',
url:'https://dev.azure.com/lims/pullrequest/106'
}),

(pr107:PullRequest {
pr_id:'PR-107',
title:'Validate Test Results',
description:'Implements result validation',
status:'Completed',
source_branch:'feature/validate-test-results',
target_branch:'main',
diff_summary:'Added result validation rules and quality checks',
url:'https://dev.azure.com/lims/pullrequest/107'
}),

(pr108:PullRequest {
pr_id:'PR-108',
title:'Approve Test Results',
description:'Implements result approval workflow',
status:'Completed',
source_branch:'feature/approve-test-results',
target_branch:'main',
diff_summary:'Added approval workflow and authorization checks',
url:'https://dev.azure.com/lims/pullrequest/108'
}),

(pr109:PullRequest {
pr_id:'PR-109',
title:'Release Approved Results',
description:'Implements result release workflow',
status:'Completed',
source_branch:'feature/release-approved-results',
target_branch:'main',
diff_summary:'Added result publication and notification workflow',
url:'https://dev.azure.com/lims/pullrequest/109'
}),

(pr110:PullRequest {
pr_id:'PR-110',
title:'Implement User Authentication',
description:'Implements authentication services',
status:'Completed',
source_branch:'feature/user-authentication',
target_branch:'main',
diff_summary:'Added login authentication token generation and validation',
url:'https://dev.azure.com/lims/pullrequest/110'
}),

(pr111:PullRequest {
pr_id:'PR-111',
title:'Implement Role-Based Access Control',
description:'Implements RBAC',
status:'Completed',
source_branch:'feature/rbac',
target_branch:'main',
diff_summary:'Added authorization checks roles and permissions',
url:'https://dev.azure.com/lims/pullrequest/111'
}),

(pr112:PullRequest {
pr_id:'PR-112',
title:'Implement Multi-Factor Authentication',
description:'Implements MFA workflow',
status:'Completed',
source_branch:'feature/mfa',
target_branch:'main',
diff_summary:'Added MFA challenge generation and verification',
url:'https://dev.azure.com/lims/pullrequest/112'
}),

(pr113:PullRequest {
pr_id:'PR-113',
title:'Implement Audit Logging',
description:'Implements audit event logging',
status:'Completed',
source_branch:'feature/audit-logging',
target_branch:'main',
diff_summary:'Added audit event creation persistence and retrieval',
url:'https://dev.azure.com/lims/pullrequest/113'
}),

// ============================================================================
// BUG FIX PRs
// ============================================================================

(pr201:PullRequest {
pr_id:'PR-201',
title:'Fix Duplicate Sample Registration Allowed',
description:'Resolves BUG-201',
status:'Completed',
source_branch:'bugfix/duplicate-sample-registration',
target_branch:'main',
diff_summary:'Added duplicate sample detection before registration',
url:'https://dev.azure.com/lims/pullrequest/201'
}),

(pr202:PullRequest {
pr_id:'PR-202',
title:'Fix Invalid Sample Type Accepted',
description:'Resolves BUG-202',
status:'Completed',
source_branch:'bugfix/invalid-sample-type',
target_branch:'main',
diff_summary:'Added sample type validation rules',
url:'https://dev.azure.com/lims/pullrequest/202'
}),

(pr203:PullRequest {
pr_id:'PR-203',
title:'Fix Sample Assigned To Wrong Department',
description:'Resolves BUG-203',
status:'Completed',
source_branch:'bugfix/sample-assignment',
target_branch:'main',
diff_summary:'Corrected laboratory routing logic',
url:'https://dev.azure.com/lims/pullrequest/203'
}),

(pr301:PullRequest {
pr_id:'PR-301',
title:'Fix Missing Result Validation Checks',
description:'Resolves BUG-301',
status:'Completed',
source_branch:'bugfix/result-validation',
target_branch:'main',
diff_summary:'Added missing validation checks before approval',
url:'https://dev.azure.com/lims/pullrequest/301'
}),

(pr302:PullRequest {
pr_id:'PR-302',
title:'Fix Unauthorized Result Approval',
description:'Resolves BUG-302',
status:'Completed',
source_branch:'bugfix/result-approval-security',
target_branch:'main',
diff_summary:'Added authorization enforcement during approval workflow',
url:'https://dev.azure.com/lims/pullrequest/302'
}),

(pr303:PullRequest {
pr_id:'PR-303',
title:'Fix Duplicate Report Distribution',
description:'Resolves BUG-303',
status:'Completed',
source_branch:'bugfix/report-distribution',
target_branch:'main',
diff_summary:'Prevented duplicate report notification delivery',
url:'https://dev.azure.com/lims/pullrequest/303'
}),

(pr401:PullRequest {
pr_id:'PR-401',
title:'Fix MFA Challenge Not Enforced',
description:'Resolves BUG-401',
status:'Completed',
source_branch:'bugfix/mfa-enforcement',
target_branch:'main',
diff_summary:'Enforced MFA challenge validation during login',
url:'https://dev.azure.com/lims/pullrequest/401'
}),

(pr402:PullRequest {
pr_id:'PR-402',
title:'Fix Audit Records Missing Approval Events',
description:'Resolves BUG-402',
status:'Completed',
source_branch:'bugfix/audit-approval-events',
target_branch:'main',
diff_summary:'Added missing audit events during result approval',
url:'https://dev.azure.com/lims/pullrequest/402'
});

RETURN count(*);

// ============================================================================
// FEATURE IMPLEMENTATION PRs & BUG FIX PRs
// ============================================================================

UNWIND [

/* Feature Work Items */

['WI-101','PR-101'],
['WI-102','PR-102'],
['WI-103','PR-103'],
['WI-104','PR-104'],
['WI-105','PR-105'],

['WI-106','PR-106'],
['WI-107','PR-107'],
['WI-108','PR-108'],
['WI-109','PR-109'],

['WI-110','PR-110'],
['WI-111','PR-111'],
['WI-112','PR-112'],
['WI-113','PR-113'],

/* Bug Fixes */

['BUG-201','PR-201'],
['BUG-202','PR-202'],
['BUG-203','PR-203'],

['BUG-301','PR-301'],
['BUG-302','PR-302'],
['BUG-303','PR-303'],

['BUG-401','PR-401'],
['BUG-402','PR-402']

] AS row

MATCH (pr:PullRequest {pr_id: row[1]})

MATCH (item)
WHERE
    (item:WorkItem AND item.work_item_id = row[0])
    OR
    (item:Bug AND item.bug_id = row[0])

MERGE (item)-[:ASSOCIATED_WITH]->(pr)

RETURN count(*) AS relationships_created;


// ============================================================================
// FEATURE COMMITS
// ============================================================================

CREATE

(commit101:Commit {
commit_id:'commit-101',
author:'kaustubh.banninthaya',
message:'Implement sample registration workflow',
timestamp:datetime('2026-01-07T10:15:00Z'),
url:'https://dev.azure.com/lims/commit/101'
}),

(commit102:Commit {
commit_id:'commit-102',
author:'aman.jha',
message:'Implement sample metadata validation',
timestamp:datetime('2026-01-08T11:30:00Z'),
url:'https://dev.azure.com/lims/commit/102'
}),

(commit103:Commit {
commit_id:'commit-103',
author:'kaustubh.banninthaya',
message:'Implement laboratory assignment',
timestamp:datetime('2026-01-09T14:00:00Z'),
url:'https://dev.azure.com/lims/commit/103'
}),

(commit104:Commit {
commit_id:'commit-104',
author:'aman.jha',
message:'Add registration exception handling',
timestamp:datetime('2026-01-10T16:10:00Z'),
url:'https://dev.azure.com/lims/commit/104'
}),

(commit105:Commit {
commit_id:'commit-105',
author:'kaustubh.banninthaya',
message:'Implement test order management',
timestamp:datetime('2026-01-13T10:45:00Z'),
url:'https://dev.azure.com/lims/commit/105'
}),

(commit106:Commit {
commit_id:'commit-106',
author:'aman.jha',
message:'Implement result entry',
timestamp:datetime('2026-01-21T09:20:00Z'),
url:'https://dev.azure.com/lims/commit/106'
}),

(commit107:Commit {
commit_id:'commit-107',
author:'kaustubh.banninthaya',
message:'Implement result validation',
timestamp:datetime('2026-01-22T13:05:00Z'),
url:'https://dev.azure.com/lims/commit/107'
}),

(commit108:Commit {
commit_id:'commit-108',
author:'aman.jha',
message:'Implement result approval',
timestamp:datetime('2026-01-23T15:40:00Z'),
url:'https://dev.azure.com/lims/commit/108'
}),

(commit109:Commit {
commit_id:'commit-109',
author:'kaustubh.banninthaya',
message:'Implement result release workflow',
timestamp:datetime('2026-01-24T17:00:00Z'),
url:'https://dev.azure.com/lims/commit/109'
}),

(commit110:Commit {
commit_id:'commit-110',
author:'aman.jha',
message:'Implement user authentication',
timestamp:datetime('2026-02-04T10:00:00Z'),
url:'https://dev.azure.com/lims/commit/110'
}),

(commit111:Commit {
commit_id:'commit-111',
author:'kaustubh.banninthaya',
message:'Implement RBAC authorization',
timestamp:datetime('2026-02-05T11:15:00Z'),
url:'https://dev.azure.com/lims/commit/111'
}),

(commit112:Commit {
commit_id:'commit-112',
author:'aman.jha',
message:'Implement MFA support',
timestamp:datetime('2026-02-06T14:25:00Z'),
url:'https://dev.azure.com/lims/commit/112'
}),

(commit113:Commit {
commit_id:'commit-113',
author:'kaustubh.banninthaya',
message:'Implement audit logging',
timestamp:datetime('2026-02-09T16:45:00Z'),
url:'https://dev.azure.com/lims/commit/113'
}),

// ============================================================================
// BUG FIX COMMITS
// ============================================================================

(commit201:Commit {
commit_id:'commit-201',
author:'aman.jha',
message:'Prevent duplicate sample registration',
timestamp:datetime('2026-01-15T09:00:00Z'),
url:'https://dev.azure.com/lims/commit/201'
}),

(commit202:Commit {
commit_id:'commit-202',
author:'kaustubh.banninthaya',
message:'Reject invalid sample types',
timestamp:datetime('2026-01-16T11:00:00Z'),
url:'https://dev.azure.com/lims/commit/202'
}),

(commit203:Commit {
commit_id:'commit-203',
author:'aman.jha',
message:'Fix laboratory routing logic',
timestamp:datetime('2026-01-17T15:30:00Z'),
url:'https://dev.azure.com/lims/commit/203'
}),

(commit301:Commit {
commit_id:'commit-301',
author:'kaustubh.banninthaya',
message:'Add missing result validation checks',
timestamp:datetime('2026-01-28T10:10:00Z'),
url:'https://dev.azure.com/lims/commit/301'
}),

(commit302:Commit {
commit_id:'commit-302',
author:'aman.jha',
message:'Enforce approval authorization',
timestamp:datetime('2026-01-29T14:15:00Z'),
url:'https://dev.azure.com/lims/commit/302'
}),

(commit303:Commit {
commit_id:'commit-303',
author:'kaustubh.banninthaya',
message:'Prevent duplicate report notifications',
timestamp:datetime('2026-01-30T16:20:00Z'),
url:'https://dev.azure.com/lims/commit/303'
}),

(commit401:Commit {
commit_id:'commit-401',
author:'aman.jha',
message:'Enforce MFA challenge verification',
timestamp:datetime('2026-02-11T11:45:00Z'),
url:'https://dev.azure.com/lims/commit/401'
}),

(commit402:Commit {
commit_id:'commit-402',
author:'kaustubh.banninthaya',
message:'Capture missing approval audit events',
timestamp:datetime('2026-02-12T15:00:00Z'),
url:'https://dev.azure.com/lims/commit/402'
});

RETURN count(*);

UNWIND [

['PR-101','commit-101'],
['PR-102','commit-102'],
['PR-103','commit-103'],
['PR-104','commit-104'],
['PR-105','commit-105'],

['PR-106','commit-106'],
['PR-107','commit-107'],
['PR-108','commit-108'],
['PR-109','commit-109'],

['PR-110','commit-110'],
['PR-111','commit-111'],
['PR-112','commit-112'],
['PR-113','commit-113'],

['PR-201','commit-201'],
['PR-202','commit-202'],
['PR-203','commit-203'],

['PR-301','commit-301'],
['PR-302','commit-302'],
['PR-303','commit-303'],

['PR-401','commit-401'],
['PR-402','commit-402']

] AS row

MATCH (pr:PullRequest {pr_id: row[0]})
MATCH (c:Commit {commit_id: row[1]})

MERGE (pr)-[:CONTAINS]->(c)

RETURN count(*) AS relationships_created;


// ============================================================================
// Commit to File mapping
// ============================================================================

UNWIND [

/* WI-101 Register Sample */

['commit-101','file-001'],
['commit-101','file-005'],
['commit-101','file-015'],

/* WI-102 Validate Metadata */

['commit-102','file-005'],

/* WI-103 Assign Laboratory */

['commit-103','file-001'],
['commit-103','file-005'],

/* WI-104 Registration Exceptions */

['commit-104','file-005'],
['commit-104','file-009'],
['commit-104','file-019'],

/* WI-105 Test Orders */

['commit-105','file-006'],
['commit-105','file-017'],

/* WI-106 Enter Results */

['commit-106','file-002'],
['commit-106','file-007'],
['commit-106','file-016'],

/* WI-107 Validate Results */

['commit-107','file-002'],
['commit-107','file-007'],

/* WI-108 Approve Results */

['commit-108','file-002'],
['commit-108','file-007'],
['commit-108','file-011'],

/* WI-109 Release Results */

['commit-109','file-002'],
['commit-109','file-007'],
['commit-109','file-004'],
['commit-109','file-008'],
['commit-109','file-013'],
['commit-109','file-020'],

/* WI-110 Authentication */

['commit-110','file-003'],
['commit-110','file-010'],
['commit-110','file-018'],

/* WI-111 RBAC */

['commit-111','file-011'],
['commit-111','file-018'],

/* WI-112 MFA */

['commit-112','file-003'],
['commit-112','file-012'],

/* WI-113 Audit Logging */

['commit-113','file-009'],
['commit-113','file-019'],

/* BUG-201 */

['commit-201','file-005'],
['commit-201','file-015'],

/* BUG-202 */

['commit-202','file-005'],

/* BUG-203 */

['commit-203','file-005'],

/* BUG-301 */

['commit-301','file-007'],

/* BUG-302 */

['commit-302','file-007'],
['commit-302','file-011'],

/* BUG-303 */

['commit-303','file-020'],
['commit-303','file-013'],

/* BUG-401 */

['commit-401','file-003'],
['commit-401','file-010'],
['commit-401','file-012'],

/* BUG-402 */

['commit-402','file-009'],
['commit-402','file-019']

] AS row

MATCH (c:Commit {commit_id: row[0]})
MATCH (f:File {file_id: row[1]})

MERGE (c)-[:MODIFIES]->(f)

RETURN count(*) AS relationships_created;

// ============================================================================
// Commit to Method mapping
// ============================================================================


UNWIND [

['commit-101','method-001'],
['commit-101','method-013'],
['commit-101','method-035'],

['commit-102','method-014'],

['commit-103','method-003'],
['commit-103','method-015'],

['commit-104','method-016'],
['commit-104','method-031'],
['commit-104','method-039'],

['commit-105','method-017'],
['commit-105','method-018'],

['commit-106','method-020'],
['commit-106','method-037'],

['commit-107','method-021'],

['commit-108','method-022'],
['commit-108','method-027'],

['commit-109','method-023'],
['commit-109','method-033'],
['commit-109','method-034'],
['commit-109','method-040'],

['commit-110','method-024'],
['commit-110','method-025'],
['commit-110','method-026'],

['commit-111','method-027'],
['commit-111','method-028'],

['commit-112','method-029'],
['commit-112','method-030'],

['commit-113','method-031'],
['commit-113','method-032'],
['commit-113','method-039'],

['commit-201','method-013'],
['commit-201','method-035'],

['commit-202','method-014'],

['commit-203','method-015'],

['commit-301','method-021'],

['commit-302','method-022'],
['commit-302','method-027'],

['commit-303','method-033'],
['commit-303','method-034'],

['commit-401','method-024'],
['commit-401','method-029'],
['commit-401','method-030'],

['commit-402','method-031'],
['commit-402','method-039']

] AS row

MATCH (c:Commit {commit_id: row[0]})
MATCH (m:Method {method_id: row[1]})

MERGE (c)-[:MODIFIES]->(m)

RETURN count(*) AS relationships_created;


UNWIND [

['commit-101','method-002'],

['commit-106','method-004'],
['commit-107','method-005'],
['commit-108','method-006'],
['commit-109','method-007'],

['commit-110','method-008'],
['commit-110','method-009'],
['commit-112','method-010'],

['commit-109','method-011'],
['commit-109','method-012']

] AS row

MATCH (c:Commit {commit_id: row[0]})
MATCH (m:Method {method_id: row[1]})

MERGE (c)-[:MODIFIES]->(m)

RETURN count(*) AS relationships_created;


UNWIND [

['commit-105','method-019'],
['commit-101','method-036'],
['commit-106','method-038'],
['commit-106','method-041']

] AS row

MATCH (c:Commit {commit_id: row[0]})
MATCH (m:Method {method_id: row[1]})

MERGE (c)-[:MODIFIES]->(m)

RETURN count(*) AS relationships_created;



// ============================================================================
// Shortcut: Work-Item/Bug to Method with IMPLEMENTED_BY
// ============================================================================


MATCH
(wi:WorkItem)-[:ASSOCIATED_WITH]->
(pr:PullRequest)-[:CONTAINS]->
(c:Commit)-[:MODIFIES]->
(m:Method)

MERGE (wi)-[:IMPLEMENTED_BY]->(m)

RETURN count(*) AS relationships_created;


MATCH
(b:Bug)-[:ASSOCIATED_WITH]->
(pr:PullRequest)-[:CONTAINS]->
(c:Commit)-[:MODIFIES]->
(m:Method)

MERGE (b)-[:IMPLEMENTED_BY]->(m)

RETURN count(*) AS relationships_created;


// ============================================================================
// Test-Suites (1 per Iteration/Sprint)
// ============================================================================

CREATE

(ts101:TestSuite {
suite_id:'TS-101',
name:'Sprint 1 - Sample Management Regression Suite',
description:'Regression coverage for sample registration, assignment and test order workflows.',
test_type:'Regression',
url:'https://dev.azure.com/lims/testsuite/101'
}),

(ts102:TestSuite {
suite_id:'TS-102',
name:'Sprint 2 - Result Processing Regression Suite',
description:'Regression coverage for result entry, validation, approval and release workflows.',
test_type:'Regression',
url:'https://dev.azure.com/lims/testsuite/102'
}),

(ts103:TestSuite {
suite_id:'TS-103',
name:'Sprint 3 - Security & Governance Regression Suite',
description:'Regression coverage for authentication, authorization, MFA and audit workflows.',
test_type:'Regression',
url:'https://dev.azure.com/lims/testsuite/103'
});

RETURN count(*);

// ============================================================================
// Test-Cases
// ============================================================================

CREATE

// ============================================================================
// Sprint 1
// ============================================================================

(tc101:TestCase {
test_case_id:'TC-101',
title:'Register Valid Sample',
description:'',
preconditions:'',
steps:'',
expected_result:'',
priority:1,
url:'https://dev.azure.com/lims/testcase/101'
}),

(tc102:TestCase {
test_case_id:'TC-102',
title:'Reject Duplicate Sample Registration',
description:'',
preconditions:'',
steps:'',
expected_result:'',
priority:1,
url:'https://dev.azure.com/lims/testcase/102'
}),

(tc103:TestCase {
test_case_id:'TC-103',
title:'Reject Invalid Sample Metadata',
description:'',
preconditions:'',
steps:'',
expected_result:'',
priority:1,
url:'https://dev.azure.com/lims/testcase/103'
}),

(tc104:TestCase {
test_case_id:'TC-104',
title:'Assign Sample To Correct Laboratory',
description:'',
preconditions:'',
steps:'',
expected_result:'',
priority:2,
url:'https://dev.azure.com/lims/testcase/104'
}),

(tc105:TestCase {
test_case_id:'TC-105',
title:'Create Test Order',
description:'',
preconditions:'',
steps:'',
expected_result:'',
priority:2,
url:'https://dev.azure.com/lims/testcase/105'
}),

(tc106:TestCase {
test_case_id:'TC-106',
title:'Handle Registration Failure',
description:'',
preconditions:'',
steps:'',
expected_result:'',
priority:3,
url:'https://dev.azure.com/lims/testcase/106'
}),

// ============================================================================
// Sprint 2
// ============================================================================

(tc201:TestCase {
test_case_id:'TC-201',
title:'Enter Valid Test Result',
description:'',
preconditions:'',
steps:'',
expected_result:'',
priority:1,
url:'https://dev.azure.com/lims/testcase/201'
}),

(tc202:TestCase {
test_case_id:'TC-202',
title:'Validate Test Result',
description:'',
preconditions:'',
steps:'',
expected_result:'',
priority:1,
url:'https://dev.azure.com/lims/testcase/202'
}),

(tc203:TestCase {
test_case_id:'TC-203',
title:'Approve Authorized Result',
description:'',
preconditions:'',
steps:'',
expected_result:'',
priority:1,
url:'https://dev.azure.com/lims/testcase/203'
}),

(tc204:TestCase {
test_case_id:'TC-204',
title:'Prevent Unauthorized Result Approval',
description:'',
preconditions:'',
steps:'',
expected_result:'',
priority:1,
url:'https://dev.azure.com/lims/testcase/204'
}),

(tc205:TestCase {
test_case_id:'TC-205',
title:'Release Approved Result To EHR',
description:'',
preconditions:'',
steps:'',
expected_result:'',
priority:1,
url:'https://dev.azure.com/lims/testcase/205'
}),

(tc206:TestCase {
test_case_id:'TC-206',
title:'Prevent Duplicate Result Distribution',
description:'',
preconditions:'',
steps:'',
expected_result:'',
priority:2,
url:'https://dev.azure.com/lims/testcase/206'
}),

// ============================================================================
// Sprint 3
// ============================================================================

(tc301:TestCase {
test_case_id:'TC-301',
title:'Successful User Login',
description:'',
preconditions:'',
steps:'',
expected_result:'',
priority:1,
url:'https://dev.azure.com/lims/testcase/301'
}),

(tc302:TestCase {
test_case_id:'TC-302',
title:'Failed Login Attempt',
description:'',
preconditions:'',
steps:'',
expected_result:'',
priority:1,
url:'https://dev.azure.com/lims/testcase/302'
}),

(tc303:TestCase {
test_case_id:'TC-303',
title:'MFA Challenge Verification',
description:'',
preconditions:'',
steps:'',
expected_result:'',
priority:1,
url:'https://dev.azure.com/lims/testcase/303'
}),

(tc304:TestCase {
test_case_id:'TC-304',
title:'Role Based Authorization Validation',
description:'',
preconditions:'',
steps:'',
expected_result:'',
priority:1,
url:'https://dev.azure.com/lims/testcase/304'
}),

(tc305:TestCase {
test_case_id:'TC-305',
title:'Audit Event Creation',
description:'',
preconditions:'',
steps:'',
expected_result:'',
priority:2,
url:'https://dev.azure.com/lims/testcase/305'
}),

(tc306:TestCase {
test_case_id:'TC-306',
title:'Audit Event During Result Approval',
description:'',
preconditions:'',
steps:'',
expected_result:'',
priority:2,
url:'https://dev.azure.com/lims/testcase/306'
});

RETURN count(*);



// ============================================================================
// Test-Suite CONTAINS-link Test-Cases VALIDATES-link to WorkItems & Bugs
// ============================================================================

UNWIND [

['TS-101','TC-101'],
['TS-101','TC-102'],
['TS-101','TC-103'],
['TS-101','TC-104'],
['TS-101','TC-105'],
['TS-101','TC-106'],

['TS-102','TC-201'],
['TS-102','TC-202'],
['TS-102','TC-203'],
['TS-102','TC-204'],
['TS-102','TC-205'],
['TS-102','TC-206'],

['TS-103','TC-301'],
['TS-103','TC-302'],
['TS-103','TC-303'],
['TS-103','TC-304'],
['TS-103','TC-305'],
['TS-103','TC-306']

] AS row

MATCH (ts:TestSuite {suite_id:row[0]})
MATCH (tc:TestCase {test_case_id:row[1]})

MERGE (ts)-[:CONTAINS]->(tc)

RETURN count(*);

UNWIND [

['TC-101','WI-101'],
['TC-102','WI-101'],
['TC-102','BUG-201'],
['TC-103','WI-102'],
['TC-103','BUG-202'],
['TC-104','WI-103'],
['TC-104','BUG-203'],
['TC-105','WI-105'],
['TC-106','WI-104'],

['TC-201','WI-106'],
['TC-202','WI-107'],
['TC-202','BUG-301'],
['TC-203','WI-108'],
['TC-204','BUG-302'],

// IMPORTANT:
// ONLY ONE TEST CASE VALIDATES RELEASE FLOW

['TC-205','WI-109'],

['TC-206','BUG-303'],

['TC-301','WI-110'],
['TC-302','WI-110'],
['TC-303','WI-112'],
['TC-303','BUG-401'],
['TC-304','WI-111'],
['TC-305','WI-113'],
['TC-306','BUG-402']

] AS row

MATCH (tc:TestCase {test_case_id:row[0]})

OPTIONAL MATCH (wi:WorkItem {work_item_id:row[1]})
OPTIONAL MATCH (bug:Bug {bug_id:row[1]})

FOREACH (_ IN CASE WHEN wi IS NOT NULL THEN [1] ELSE [] END |
    MERGE (tc)-[:VALIDATES]->(wi)
)

FOREACH (_ IN CASE WHEN bug IS NOT NULL THEN [1] ELSE [] END |
    MERGE (tc)-[:VALIDATES]->(bug)
)

RETURN count(*);


// ============================================================================
// Deployment Folder & YAML Files
// ============================================================================

CREATE

(folder011:Folder {
folder_id:'folder-011',
name:'pipelines',
path:'/deployment/pipelines'
}),

(file021:File {
file_id:'file-022',
name:'sample-service-build.yml',
path:'/deployment/pipelines/sample-service-build.yml',
language:'YAML'
}),

(file022:File {
file_id:'file-023',
name:'result-service-build.yml',
path:'/deployment/pipelines/result-service-build.yml',
language:'YAML'
}),

(file023:File {
file_id:'file-024',
name:'security-service-build.yml',
path:'/deployment/pipelines/security-service-build.yml',
language:'YAML'
}),

(file024:File {
file_id:'file-025',
name:'integration-service-build.yml',
path:'/deployment/pipelines/integration-service-build.yml',
language:'YAML'
});

RETURN count(*);

UNWIND [

['folder-010','folder-011'],

['folder-011','file-021'],
['folder-011','file-022'],
['folder-011','file-023'],
['folder-011','file-024']

] AS row

MATCH (parent:Folder {folder_id:row[0]})

OPTIONAL MATCH (childFolder:Folder {folder_id:row[1]})
OPTIONAL MATCH (childFile:File {file_id:row[1]})

FOREACH (_ IN CASE WHEN childFolder IS NOT NULL THEN [1] ELSE [] END |
    MERGE (parent)-[:CONTAINS]->(childFolder)
)

FOREACH (_ IN CASE WHEN childFile IS NOT NULL THEN [1] ELSE [] END |
    MERGE (parent)-[:CONTAINS]->(childFile)
)

RETURN count(*);

// ============================================================================
// Pipelines
// ============================================================================

CREATE

(pipe001:Pipeline {
pipeline_id:'PIPE-001',
name:'API Pipeline',
yaml_path:'/deployment/pipelines/sample-service-build.yml',
url:'https://dev.azure.com/lims/pipelines/001'
}),

(pipe002:Pipeline {
pipeline_id:'PIPE-002',
name:'Core Services Pipeline',
yaml_path:'/deployment/pipelines/result-service-build.yml',
url:'https://dev.azure.com/lims/pipelines/002'
}),

(pipe003:Pipeline {
pipeline_id:'PIPE-003',
name:'Security Pipeline',
yaml_path:'/deployment/pipelines/security-service-build.yml',
url:'https://dev.azure.com/lims/pipelines/003'
}),

(pipe004:Pipeline {
pipeline_id:'PIPE-004',
name:'Integration Pipeline',
yaml_path:'/deployment/pipelines/integration-service-build.yml',
url:'https://dev.azure.com/lims/pipelines/004'
});

RETURN count(*);

// ============================================================================
// Artifacts
// ============================================================================

CREATE

(art001:Artifact {
artifact_id:'ART-001',
name:'sample-service',
version:'1.0.0',
artifact_type:'DockerImage',
created_date:datetime('2026-01-20T18:00:00Z'),
url:'https://acr.company.com/sample-service:1.0.0'
}),

(art002:Artifact {
artifact_id:'ART-002',
name:'sample-service',
version:'1.1.0',
artifact_type:'DockerImage',
created_date:datetime('2026-02-16T18:00:00Z'),
url:'https://acr.company.com/sample-service:1.1.0'
}),

(art003:Artifact {
artifact_id:'ART-003',
name:'result-service',
version:'2.0.0',
artifact_type:'DockerImage',
created_date:datetime('2026-02-02T18:00:00Z'),
url:'https://acr.company.com/result-service:2.0.0'
}),

(art004:Artifact {
artifact_id:'ART-004',
name:'security-service',
version:'2.0.0',
artifact_type:'DockerImage',
created_date:datetime('2026-02-02T18:00:00Z'),
url:'https://acr.company.com/security-service:2.0.0'
}),

(art005:Artifact {
artifact_id:'ART-005',
name:'security-service',
version:'3.0.0',
artifact_type:'DockerImage',
created_date:datetime('2026-02-16T18:00:00Z'),
url:'https://acr.company.com/security-service:3.0.0'
}),

(art006:Artifact {
artifact_id:'ART-006',
name:'integration-service',
version:'2.0.0',
artifact_type:'DockerImage',
created_date:datetime('2026-02-02T18:00:00Z'),
url:'https://acr.company.com/integration-service:2.0.0'
});

RETURN count(*);

// ============================================================================
// Releases & Environments
// ============================================================================

CREATE

(rel001:Release {
release_id:'REL-001',
name:'2026.1: Sprint 1 Release',
release_number:'2026.1',
created_date:datetime('2026-01-20T18:00:00Z')
}),

(rel002:Release {
release_id:'REL-002',
name:'2026.2: Sprint 2 Release',
release_number:'2026.2',
created_date:datetime('2026-02-02T18:00:00Z')
}),

(rel003:Release {
release_id:'REL-003',
name:'2026.3: Sprint 3 Release',
release_number:'2026.3',
created_date:datetime('2026-02-16T18:00:00Z')
}),

(env001:Environment {
environment_id:'ENV-PRD-US',
name:'Production US',
url:'https://k8s.company.com/prd-us'
}),

(env002:Environment {
environment_id:'ENV-PRD-EU',
name:'Production EU',
url:'https://k8s.company.com/prd-eu'
});

RETURN count(*);

// ============================================================================
// Folder -> Pipeline Build Ownership
// ============================================================================

UNWIND [

['folder-003','PIPE-001'], // controllers -> API

['folder-004','PIPE-002'], // services -> Core Services
['folder-007','PIPE-002'], // persistence -> Core Services
['folder-008','PIPE-002'], // notifications -> Core Services

['folder-005','PIPE-003'], // security -> Security

['folder-006','PIPE-004']  // integrations -> Integration

] AS row

MATCH (f:Folder {folder_id: row[0]})
MATCH (p:Pipeline {pipeline_id: row[1]})

MERGE (f)-[:BUILDS]->(p)

RETURN count(*) AS relationships_created;

// ============================================================================
// Pipeline PRODUCED Artifact
// ============================================================================

UNWIND [

['PIPE-001','ART-001'],
['PIPE-001','ART-002'],

['PIPE-002','ART-003'],

['PIPE-003','ART-004'],
['PIPE-003','ART-005'],

['PIPE-004','ART-006']

] AS row

MATCH (p:Pipeline {pipeline_id:row[0]})
MATCH (a:Artifact {artifact_id:row[1]})

MERGE (p)-[:PRODUCED]->(a)

RETURN count(*);

// ============================================================================
// Release Lineage & Iterations
// ============================================================================

UNWIND [

['REL-001','ITER-001'],
['REL-002','ITER-002'],
['REL-003','ITER-003']

] AS row

MATCH (r:Release {release_id:row[0]})
MATCH (i:Iteration {iteration_id:row[1]})

MERGE (r)-[:CREATED_FROM]->(i)

RETURN count(*);

UNWIND [

['REL-001','REL-002'],
['REL-002','REL-003']

] AS row

MATCH (r1:Release {release_id:row[0]})
MATCH (r2:Release {release_id:row[1]})

MERGE (r1)-[:NEXT_RELEASE]->(r2)

RETURN count(*);

// ============================================================================
// Release → Pipeline
// ============================================================================

UNWIND [

['REL-001','PIPE-001'],

['REL-002','PIPE-002'],
['REL-002','PIPE-003'],
['REL-002','PIPE-004'],

['REL-003','PIPE-001'],
['REL-003','PIPE-003']

] AS row

MATCH (r:Release {release_id:row[0]})
MATCH (p:Pipeline {pipeline_id:row[1]})

MERGE (r)-[:DEPLOYED_BY]->(p)

RETURN count(*);

// ============================================================================
// Release → Artifact
// ============================================================================

UNWIND [

['REL-001','ART-001'],

['REL-002','ART-003'],
['REL-002','ART-004'],
['REL-002','ART-006'],

['REL-003','ART-002'],
['REL-003','ART-005']

] AS row

MATCH (r:Release {release_id:row[0]})
MATCH (a:Artifact {artifact_id:row[1]})

MERGE (r)-[:INCLUDES]->(a)

RETURN count(*);

// ============================================================================
// Environment State
// ============================================================================

UNWIND [

['ENV-PRD-US','REL-001'],
['ENV-PRD-EU','REL-002']

] AS row

MATCH (e:Environment {environment_id:row[0]})
MATCH (r:Release {release_id:row[1]})

MERGE (e)-[:CURRENTLY_AT]->(r)

MERGE (e)-[:DEPLOYED {
deployment_timestamp: datetime('2026-02-20T12:00:00Z'),
deployment_status:'Succeeded'
}]->(r)

RETURN count(*);

// ============================================================================
// Releases AFFECTS Flows
// ============================================================================

MATCH
(r:Release)-[:CREATED_FROM]->(:Iteration)
      -[:CONTAINS]->(item)
      -[:IMPLEMENTED_BY]->(:Method)
      -[:PART_OF]->(f:Flow)

WHERE item:WorkItem OR item:Bug

MERGE (r)-[:AFFECTS]->(f)

RETURN count(*) AS relationships_created;



// ============================================================================
// Exceptions
// ============================================================================

CREATE

(exc001:ExceptionType {
exception_name:'TimeoutException',
description:'Operation exceeded allowed execution time.'
}),

(exc002:ExceptionType {
exception_name:'IOException',
description:'External integration or communication failure.'
}),

(exc003:ExceptionType {
exception_name:'ValidationException',
description:'Business validation failure.'
}),

(exc004:ExceptionType {
exception_name:'AuthorizationException',
description:'User authorization failure.'
}),

(exc005:ExceptionType {
exception_name:'DatabaseException',
description:'Database access or persistence failure.'
})

RETURN count(*) AS exception_types_created;



// ============================================================================
// Flow Metrics imported
// docker run -d `
//    --name omnibus-oracle-neo4j `
//    -p 7474:7474 `
//    -p 7687:7687 `
//    -e NEO4J_AUTH=neo4j/omnibus-oracle-2026 `
//    neo4j:5-community
// docker cp .\omnibus-almer\docs\poc_test_data\flow_metrics_daily.csv omnibus-oracle-neo4j:/var/lib/neo4j/import/
// docker cp .\omnibus-almer\docs\poc_test_data\flow_metric_exceptions.csv omnibus-oracle-neo4j:/var/lib/neo4j/import/
// ============================================================================

LOAD CSV WITH HEADERS
FROM 'file:///flow_metrics_daily.csv'
AS row

MATCH (f:Flow {name: row.flow_name})
MATCH (e:Environment {name: row.environment_name})

CREATE (m:FlowMetric {
    metric_id: row.metric_id,

    period_type: row.period_type,

    period_start: datetime(row.period_start),
    period_end: datetime(row.period_end),

    total_calls: toInteger(row.total_calls),
    exception_count: toInteger(row.exception_count),

    avg_duration_ms: toFloat(row.avg_duration_ms),
    min_duration_ms: toFloat(row.min_duration_ms),
    max_duration_ms: toFloat(row.max_duration_ms),

    fragility_score: toFloat(row.fragility_score),

    criticality_score: 0.0,
    risk_score: 0.0
})

CREATE (f)-[:HAS_METRIC]->(m)

CREATE (m)-[:OBSERVED_IN]->(e);


MATCH (f:Flow)-[:HAS_METRIC]->(m:FlowMetric)-[:OBSERVED_IN]->(e:Environment)

WITH
    f,
    e,
    m

ORDER BY m.period_start

WITH
    f,
    e,
    collect(m) AS metrics

UNWIND range(1, size(metrics)-1) AS idx

WITH
    metrics[idx] AS current_metric,
    metrics[idx-1] AS previous_metric

MERGE (current_metric)-[:PREVIOUS]->(previous_metric)

RETURN count(*);

LOAD CSV WITH HEADERS
FROM 'file:///flow_metric_exceptions.csv'
AS row

MATCH (m:FlowMetric {
    metric_id: row.metric_id
})

MATCH (e:ExceptionType {
    exception_name: row.exception_name
})

CREATE (m)-[:HAS_EXCEPTION {
    count: toInteger(row.count)
}]->(e);



// ============================================================================
// Scoring
// ============================================================================

MATCH (e:Environment)

MATCH
(m:FlowMetric)-[:OBSERVED_IN]->(e)

WITH
e,
m.period_start AS period_start,
sum(m.total_calls) AS total_calls_all_flows

MATCH
(metric:FlowMetric)-[:OBSERVED_IN]->(e)

WHERE metric.period_start = period_start

SET metric.criticality_score =
CASE
WHEN total_calls_all_flows = 0
THEN 0.0
ELSE toFloat(metric.total_calls) / toFloat(total_calls_all_flows)
END

RETURN count(metric);

MATCH (m:FlowMetric)

SET m.risk_score =
m.criticality_score
*
m.fragility_score

RETURN count(m);

CREATE INDEX flowmetric_metric_id
IF NOT EXISTS
FOR (m:FlowMetric)
ON (m.metric_id);

CREATE INDEX flowmetric_period_start
IF NOT EXISTS
FOR (m:FlowMetric)
ON (m.period_start);

CREATE INDEX flow_name
IF NOT EXISTS
FOR (f:Flow)
ON (f.name);


// ============================================================================
// Monthly Flow Metric
// ============================================================================


MATCH
(f:Flow)-[:HAS_METRIC]->(m:FlowMetric)-[:OBSERVED_IN]->(e:Environment)

WHERE m.period_type = 'DAILY'

WITH
    f,
    e,
    m.period_start.year AS year,
    m.period_start.month AS month,
    collect(m) AS metrics

CREATE (monthly:FlowMetric {
    metric_id: randomUUID(),

    period_type:'MONTHLY',

    period_start: datetime({
        year: year,
        month: month,
        day: 1
    }),

    period_end: datetime({
        year: year,
        month: month,
        day: 28
    }),

    total_calls:
        reduce(x=0, m IN metrics | x + m.total_calls),

    exception_count:
        reduce(x=0, m IN metrics | x + m.exception_count),

    avg_duration_ms:
        reduce(x=0.0, m IN metrics | x + m.avg_duration_ms)
        / size(metrics),

    min_duration_ms:
        reduce(v=999999.0, m IN metrics |
            CASE
                WHEN m.min_duration_ms < v
                THEN m.min_duration_ms
                ELSE v
            END
        ),

    max_duration_ms:
        reduce(v=0.0, m IN metrics |
            CASE
                WHEN m.max_duration_ms > v
                THEN m.max_duration_ms
                ELSE v
            END
        ),

    fragility_score:
        CASE
            WHEN reduce(x=0, m IN metrics | x + m.total_calls) = 0
            THEN 0.0
            ELSE
                toFloat(
                    reduce(x=0, m IN metrics | x + m.exception_count)
                )
                /
                toFloat(
                    reduce(x=0, m IN metrics | x + m.total_calls)
                )
        END,

    criticality_score:0.0,
    risk_score:0.0
})

CREATE (f)-[:HAS_METRIC]->(monthly)
CREATE (monthly)-[:OBSERVED_IN]->(e)

RETURN count(monthly);


MATCH
(f:Flow)-[:HAS_METRIC]->(m:FlowMetric)-[:OBSERVED_IN]->(e:Environment)

WHERE m.period_type='MONTHLY'

WITH
f,
e,
m

ORDER BY m.period_start

WITH
f,
e,
collect(m) AS metrics

UNWIND range(1,size(metrics)-1) AS idx

WITH
metrics[idx] AS current_metric,
metrics[idx-1] AS previous_metric

MERGE
(current_metric)-[:PREVIOUS]->(previous_metric)

RETURN count(*);


// ============================================================================
// Monthly Flow Metric Scoring
// ============================================================================

MATCH (e:Environment)

MATCH
(m:FlowMetric)-[:OBSERVED_IN]->(e)

WHERE m.period_type='MONTHLY'

WITH
e,
m.period_start AS period_start,
sum(m.total_calls) AS total_calls_all_flows

MATCH
(metric:FlowMetric)-[:OBSERVED_IN]->(e)

WHERE
metric.period_type='MONTHLY'
AND metric.period_start = period_start

SET metric.criticality_score =
CASE
WHEN total_calls_all_flows = 0
THEN 0.0
ELSE
toFloat(metric.total_calls)
/
toFloat(total_calls_all_flows)
END

RETURN count(metric);

MATCH (m:FlowMetric)

WHERE m.period_type='MONTHLY'

SET m.risk_score =
m.criticality_score
*
m.fragility_score

RETURN count(m);



// ============================================================================
// INCIDENTS
// ============================================================================

CREATE

(inc001:Incident {
incident_id:'INC-2026-001',
title:'Production Report Distribution Failures',
description:'Laboratory result reports intermittently failed to reach external EHR systems. Users reported delayed report availability.',
severity:'Critical',
status:'Resolved',
environment_id:'ENV-PRD-US',
root_cause:'External EHR integration timeouts introduced after Sprint 2 release.',
resolution:'Retry handling and timeout configuration corrected.',
workaround:'Manual report distribution performed by support staff.',
url:'https://servicenow.company.com/incidents/INC-2026-001',
embedding_vector:[]
}),

(inc002:Incident {
incident_id:'INC-2026-002',
title:'Unauthorized Result Approval Attempt',
description:'User without approval privileges was able to access approval workflow.',
severity:'High',
status:'Resolved',
environment_id:'ENV-PRD-US',
root_cause:'Authorization validation gap in approval workflow.',
resolution:'RBAC enforcement implemented and deployed.',
workaround:'Approval access manually restricted.',
url:'https://servicenow.company.com/incidents/INC-2026-002',
embedding_vector:[]
}),

(inc003:Incident {
incident_id:'INC-2026-003',
title:'MFA Challenge Not Enforced',
description:'Users were intermittently authenticated without MFA verification.',
severity:'Critical',
status:'Resolved',
environment_id:'ENV-PRD-EU',
root_cause:'MFA challenge validation not executed under specific authentication paths.',
resolution:'Challenge verification logic corrected and redeployed.',
workaround:'Manual monitoring of privileged account logins.',
url:'https://servicenow.company.com/incidents/INC-2026-003',
embedding_vector:[]
}),

(inc004:Incident {
incident_id:'INC-2026-004',
title:'Invalid Sample Metadata Accepted',
description:'Sample registration accepted unsupported sample types.',
severity:'Medium',
status:'Resolved',
environment_id:'ENV-PRD-EU',
root_cause:'Metadata validation rules incomplete.',
resolution:'Validation logic expanded and test coverage increased.',
workaround:'Manual review of sample registrations.',
url:'https://servicenow.company.com/incidents/INC-2026-004',
embedding_vector:[]
})

RETURN count(*);


// ============================================================================
// INCIDENT -> ENVIRONMENT
// ============================================================================

UNWIND [

['INC-2026-001','ENV-PRD-US'],
['INC-2026-002','ENV-PRD-US'],

['INC-2026-003','ENV-PRD-EU'],
['INC-2026-004','ENV-PRD-EU']

] AS row

MATCH (inc:Incident {incident_id: row[0]})
MATCH (env:Environment {environment_id: row[1]})

MERGE (inc)-[:RAISED_IN]->(env)

RETURN count(*) AS relationships_created;