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
content: '',
embedding_vector: []
}),

(sec002:DocumentSection {
section_id: 'DOC001_SEC02',
title: 'Sample Accessioning',
section_order: 2,
content: '',
embedding_vector: []
}),

(sec003:DocumentSection {
section_id: 'DOC001_SEC03',
title: 'Test Order Management',
section_order: 3,
content: '',
embedding_vector: []
}),

(sec004:DocumentSection {
section_id: 'DOC001_SEC04',
title: 'Result Entry',
section_order: 4,
content: '',
embedding_vector: []
}),

(sec005:DocumentSection {
section_id: 'DOC001_SEC05',
title: 'Result Validation',
section_order: 5,
content: '',
embedding_vector: []
}),

(sec006:DocumentSection {
section_id: 'DOC001_SEC06',
title: 'Result Approval',
section_order: 6,
content: '',
embedding_vector: []
}),

(sec007:DocumentSection {
section_id: 'DOC001_SEC07',
title: 'Report Generation',
section_order: 7,
content: '',
embedding_vector: []
}),

(sec008:DocumentSection {
section_id: 'DOC001_SEC08',
title: 'User Authentication',
section_order: 8,
content: '',
embedding_vector: []
}),

(sec009:DocumentSection {
section_id: 'DOC001_SEC09',
title: 'Role-Based Access Control',
section_order: 9,
content: '',
embedding_vector: []
}),

(sec010:DocumentSection {
section_id: 'DOC001_SEC10',
title: 'Audit Trail Requirements',
section_order: 10,
content: '',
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
content: '',
embedding_vector: []
}),

(sec012:DocumentSection {
section_id: 'DOC002_SEC02',
title: 'API Layer Architecture',
section_order: 2,
content: '',
embedding_vector: []
}),

(sec013:DocumentSection {
section_id: 'DOC002_SEC03',
title: 'Business Services Architecture',
section_order: 3,
content: '',
embedding_vector: []
}),

(sec014:DocumentSection {
section_id: 'DOC002_SEC04',
title: 'Authentication & Authorization Architecture',
section_order: 4,
content: '',
embedding_vector: []
}),

(sec015:DocumentSection {
section_id: 'DOC002_SEC05',
title: 'Notification Architecture',
section_order: 5,
content: '',
embedding_vector: []
}),

(sec016:DocumentSection {
section_id: 'DOC002_SEC06',
title: 'Database Architecture',
section_order: 6,
content: '',
embedding_vector: []
}),

(sec017:DocumentSection {
section_id: 'DOC002_SEC07',
title: 'Integration Architecture',
section_order: 7,
content: '',
embedding_vector: []
}),

(sec018:DocumentSection {
section_id: 'DOC002_SEC08',
title: 'Deployment Architecture',
section_order: 8,
content: '',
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
content: '',
embedding_vector: []
}),

(sec020:DocumentSection {
section_id: 'DOC003_SEC02',
title: 'Validate Sample Metadata',
section_order: 2,
content: '',
embedding_vector: []
}),

(sec021:DocumentSection {
section_id: 'DOC003_SEC03',
title: 'Assign Laboratory',
section_order: 3,
content: '',
embedding_vector: []
}),

(sec022:DocumentSection {
section_id: 'DOC003_SEC04',
title: 'Handle Registration Exceptions',
section_order: 4,
content: '',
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
content: '',
embedding_vector: []
}),

(sec024:DocumentSection {
section_id: 'DOC004_SEC02',
title: 'Validate Test Results',
section_order: 2,
content: '',
embedding_vector: []
}),

(sec025:DocumentSection {
section_id: 'DOC004_SEC03',
title: 'Approve Test Results',
section_order: 3,
content: '',
embedding_vector: []
}),

(sec026:DocumentSection {
section_id: 'DOC004_SEC04',
title: 'Release Approved Results',
section_order: 4,
content: '',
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
content: '',
embedding_vector: []
}),

(sec028:DocumentSection {
section_id: 'DOC005_SEC02',
title: 'Incident Triage',
section_order: 2,
content: '',
embedding_vector: []
}),

(sec029:DocumentSection {
section_id: 'DOC005_SEC03',
title: 'Common Failure Scenarios',
section_order: 3,
content: '',
embedding_vector: []
}),

(sec030:DocumentSection {
section_id: 'DOC005_SEC04',
title: 'Recovery Procedures',
section_order: 4,
content: '',
embedding_vector: []
}),

(sec031:DocumentSection {
section_id: 'DOC005_SEC05',
title: 'Escalation Procedures',
section_order: 5,
content: '',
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
content: '',
embedding_vector: []
}),

(sec033:DocumentSection {
section_id: 'DOC006_SEC02',
title: 'Authorization Standards',
section_order: 2,
content: '',
embedding_vector: []
}),

(sec034:DocumentSection {
section_id: 'DOC006_SEC03',
title: 'Multi-Factor Authentication Requirements',
section_order: 3,
content: '',
embedding_vector: []
}),

(sec035:DocumentSection {
section_id: 'DOC006_SEC04',
title: 'Audit Logging Standards',
section_order: 4,
content: '',
embedding_vector: []
}),

(sec036:DocumentSection {
section_id: 'DOC006_SEC05',
title: 'Data Retention Requirements',
section_order: 5,
content: '',
embedding_vector: []
}),

(sec037:DocumentSection {
section_id: 'DOC006_SEC06',
title: 'Security Vulnerability Management',
section_order: 6,
content: '',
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
description:'',
acceptance_criteria:'',
embedding_vector:[]
}),

(wi102:WorkItem {
work_item_id:'WI-102',
title:'Validate Sample Metadata',
work_item_type:'User Story',
state:'Done',
priority:'High',
description:'',
acceptance_criteria:'',
embedding_vector:[]
}),

(wi103:WorkItem {
work_item_id:'WI-103',
title:'Assign Sample To Laboratory',
work_item_type:'User Story',
state:'Done',
priority:'Medium',
description:'',
acceptance_criteria:'',
embedding_vector:[]
}),

(wi104:WorkItem {
work_item_id:'WI-104',
title:'Handle Registration Exceptions',
work_item_type:'User Story',
state:'Done',
priority:'Medium',
description:'',
acceptance_criteria:'',
embedding_vector:[]
}),

(wi105:WorkItem {
work_item_id:'WI-105',
title:'Manage Test Orders',
work_item_type:'User Story',
state:'Done',
priority:'High',
description:'',
acceptance_criteria:'',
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
description:'',
acceptance_criteria:'',
embedding_vector:[]
}),

(wi107:WorkItem {
work_item_id:'WI-107',
title:'Validate Test Results',
work_item_type:'User Story',
state:'Done',
priority:'High',
description:'',
acceptance_criteria:'',
embedding_vector:[]
}),

(wi108:WorkItem {
work_item_id:'WI-108',
title:'Approve Test Results',
work_item_type:'User Story',
state:'Done',
priority:'High',
description:'',
acceptance_criteria:'',
embedding_vector:[]
}),

(wi109:WorkItem {
work_item_id:'WI-109',
title:'Release Approved Results',
work_item_type:'User Story',
state:'Done',
priority:'High',
description:'',
acceptance_criteria:'',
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
description:'',
acceptance_criteria:'',
embedding_vector:[]
}),

(wi111:WorkItem {
work_item_id:'WI-111',
title:'Implement Role-Based Access Control',
work_item_type:'User Story',
state:'Done',
priority:'High',
description:'',
acceptance_criteria:'',
embedding_vector:[]
}),

(wi112:WorkItem {
work_item_id:'WI-112',
title:'Implement Multi-Factor Authentication',
work_item_type:'User Story',
state:'Done',
priority:'Medium',
description:'',
acceptance_criteria:'',
embedding_vector:[]
}),

(wi113:WorkItem {
work_item_id:'WI-113',
title:'Implement Audit Logging',
work_item_type:'User Story',
state:'Done',
priority:'Medium',
description:'',
acceptance_criteria:'',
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
description:'',
root_cause:'',
resolution:'',
embedding_vector:[]
}),

(bug202:Bug {
bug_id:'BUG-202',
title:'Invalid Sample Type Accepted',
state:'Closed',
priority:'High',
description:'',
root_cause:'',
resolution:'',
embedding_vector:[]
}),

(bug203:Bug {
bug_id:'BUG-203',
title:'Sample Assigned To Wrong Department',
state:'Closed',
priority:'Medium',
description:'',
root_cause:'',
resolution:'',
embedding_vector:[]
}),

(bug301:Bug {
bug_id:'BUG-301',
title:'Missing Result Validation Checks',
state:'Closed',
priority:'Critical',
description:'',
root_cause:'',
resolution:'',
embedding_vector:[]
}),

(bug302:Bug {
bug_id:'BUG-302',
title:'Unauthorized Result Approval',
state:'Closed',
priority:'Critical',
description:'',
root_cause:'',
resolution:'',
embedding_vector:[]
}),

(bug303:Bug {
bug_id:'BUG-303',
title:'Duplicate Report Distribution',
state:'Closed',
priority:'Medium',
description:'',
root_cause:'',
resolution:'',
embedding_vector:[]
}),

(bug401:Bug {
bug_id:'BUG-401',
title:'MFA Challenge Not Enforced',
state:'Closed',
priority:'Critical',
description:'',
root_cause:'',
resolution:'',
embedding_vector:[]
}),

(bug402:Bug {
bug_id:'BUG-402',
title:'Audit Records Missing Approval Events',
state:'Closed',
priority:'High',
description:'',
root_cause:'',
resolution:'',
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

MATCH

(iter1:Iteration {iteration_id:'ITER-001'}),
(iter2:Iteration {iteration_id:'ITER-002'}),
(iter3:Iteration {iteration_id:'ITER-003'}),

(wi101:WorkItem {work_item_id:'WI-101'}),
(wi102:WorkItem {work_item_id:'WI-102'}),
(wi103:WorkItem {work_item_id:'WI-103'}),
(wi104:WorkItem {work_item_id:'WI-104'}),
(wi105:WorkItem {work_item_id:'WI-105'}),

(wi106:WorkItem {work_item_id:'WI-106'}),
(wi107:WorkItem {work_item_id:'WI-107'}),
(wi108:WorkItem {work_item_id:'WI-108'}),
(wi109:WorkItem {work_item_id:'WI-109'}),

(wi110:WorkItem {work_item_id:'WI-110'}),
(wi111:WorkItem {work_item_id:'WI-111'}),
(wi112:WorkItem {work_item_id:'WI-112'}),
(wi113:WorkItem {work_item_id:'WI-113'}),

(bug201:Bug {bug_id:'BUG-201'}),
(bug202:Bug {bug_id:'BUG-202'}),
(bug203:Bug {bug_id:'BUG-203'}),

(bug301:Bug {bug_id:'BUG-301'}),
(bug302:Bug {bug_id:'BUG-302'}),
(bug303:Bug {bug_id:'BUG-303'}),

(bug401:Bug {bug_id:'BUG-401'}),
(bug402:Bug {bug_id:'BUG-402'})

CREATE

(iter1)-[:CONTAINS]->(wi101),
(iter1)-[:CONTAINS]->(wi102),
(iter1)-[:CONTAINS]->(wi103),
(iter1)-[:CONTAINS]->(wi104),
(iter1)-[:CONTAINS]->(wi105),

(iter2)-[:CONTAINS]->(wi106),
(iter2)-[:CONTAINS]->(wi107),
(iter2)-[:CONTAINS]->(wi108),
(iter2)-[:CONTAINS]->(wi109),

(iter3)-[:CONTAINS]->(wi110),
(iter3)-[:CONTAINS]->(wi111),
(iter3)-[:CONTAINS]->(wi112),
(iter3)-[:CONTAINS]->(wi113),

(iter1)-[:CONTAINS]->(bug201),
(iter1)-[:CONTAINS]->(bug202),
(iter1)-[:CONTAINS]->(bug203),

(iter2)-[:CONTAINS]->(bug301),
(iter2)-[:CONTAINS]->(bug302),
(iter2)-[:CONTAINS]->(bug303),

(iter3)-[:CONTAINS]->(bug401),
(iter3)-[:CONTAINS]->(bug402)

RETURN count(*) AS relationships_created;


// ============================================================================
// CONNECTION BETWEEN DOCS & WORK-ITEMS & BUGS
// ============================================================================


MATCH

(wi101:WorkItem {work_item_id:'WI-101'}),
(wi102:WorkItem {work_item_id:'WI-102'}),
(wi103:WorkItem {work_item_id:'WI-103'}),
(wi104:WorkItem {work_item_id:'WI-104'}),
(wi105:WorkItem {work_item_id:'WI-105'}),
(wi106:WorkItem {work_item_id:'WI-106'}),
(wi107:WorkItem {work_item_id:'WI-107'}),
(wi108:WorkItem {work_item_id:'WI-108'}),
(wi109:WorkItem {work_item_id:'WI-109'}),
(wi110:WorkItem {work_item_id:'WI-110'}),
(wi111:WorkItem {work_item_id:'WI-111'}),
(wi112:WorkItem {work_item_id:'WI-112'}),
(wi113:WorkItem {work_item_id:'WI-113'}),

(bug201:Bug {bug_id:'BUG-201'}),
(bug202:Bug {bug_id:'BUG-202'}),
(bug203:Bug {bug_id:'BUG-203'}),
(bug301:Bug {bug_id:'BUG-301'}),
(bug302:Bug {bug_id:'BUG-302'}),
(bug303:Bug {bug_id:'BUG-303'}),
(bug401:Bug {bug_id:'BUG-401'}),
(bug402:Bug {bug_id:'BUG-402'}),

(sec001:DocumentSection {section_id:'DOC001_SEC01'}),
(sec002:DocumentSection {section_id:'DOC001_SEC02'}),
(sec003:DocumentSection {section_id:'DOC001_SEC03'}),
(sec004:DocumentSection {section_id:'DOC001_SEC04'}),
(sec005:DocumentSection {section_id:'DOC001_SEC05'}),
(sec006:DocumentSection {section_id:'DOC001_SEC06'}),
(sec007:DocumentSection {section_id:'DOC001_SEC07'}),
(sec008:DocumentSection {section_id:'DOC001_SEC08'}),
(sec009:DocumentSection {section_id:'DOC001_SEC09'}),
(sec010:DocumentSection {section_id:'DOC001_SEC10'}),

(sec014:DocumentSection {section_id:'DOC002_SEC04'}),

(sec019:DocumentSection {section_id:'DOC003_SEC01'}),
(sec020:DocumentSection {section_id:'DOC003_SEC02'}),
(sec021:DocumentSection {section_id:'DOC003_SEC03'}),
(sec022:DocumentSection {section_id:'DOC003_SEC04'}),

(sec023:DocumentSection {section_id:'DOC004_SEC01'}),
(sec024:DocumentSection {section_id:'DOC004_SEC02'}),
(sec025:DocumentSection {section_id:'DOC004_SEC03'}),
(sec026:DocumentSection {section_id:'DOC004_SEC04'}),

(sec032:DocumentSection {section_id:'DOC006_SEC01'}),
(sec033:DocumentSection {section_id:'DOC006_SEC02'}),
(sec034:DocumentSection {section_id:'DOC006_SEC03'}),
(sec035:DocumentSection {section_id:'DOC006_SEC04'})

CREATE

// ============================================================================
// WORK ITEMS
// ============================================================================

(wi101)-[:REFERENCES {similarity_score:0.0}]->(sec001),
(wi101)-[:REFERENCES {similarity_score:0.0}]->(sec019),

(wi102)-[:REFERENCES {similarity_score:0.0}]->(sec020),
(wi102)-[:REFERENCES {similarity_score:0.0}]->(sec002),

(wi103)-[:REFERENCES {similarity_score:0.0}]->(sec021),

(wi104)-[:REFERENCES {similarity_score:0.0}]->(sec022),

(wi105)-[:REFERENCES {similarity_score:0.0}]->(sec003),

(wi106)-[:REFERENCES {similarity_score:0.0}]->(sec023),
(wi106)-[:REFERENCES {similarity_score:0.0}]->(sec004),

(wi107)-[:REFERENCES {similarity_score:0.0}]->(sec024),
(wi107)-[:REFERENCES {similarity_score:0.0}]->(sec005),

(wi108)-[:REFERENCES {similarity_score:0.0}]->(sec025),
(wi108)-[:REFERENCES {similarity_score:0.0}]->(sec006),
(wi108)-[:REFERENCES {similarity_score:0.0}]->(sec033),

(wi109)-[:REFERENCES {similarity_score:0.0}]->(sec026),
(wi109)-[:REFERENCES {similarity_score:0.0}]->(sec007),

(wi110)-[:REFERENCES {similarity_score:0.0}]->(sec008),
(wi110)-[:REFERENCES {similarity_score:0.0}]->(sec032),
(wi110)-[:REFERENCES {similarity_score:0.0}]->(sec014),

(wi111)-[:REFERENCES {similarity_score:0.0}]->(sec009),
(wi111)-[:REFERENCES {similarity_score:0.0}]->(sec033),
(wi111)-[:REFERENCES {similarity_score:0.0}]->(sec014),

(wi112)-[:REFERENCES {similarity_score:0.0}]->(sec034),
(wi112)-[:REFERENCES {similarity_score:0.0}]->(sec008),

(wi113)-[:REFERENCES {similarity_score:0.0}]->(sec035),
(wi113)-[:REFERENCES {similarity_score:0.0}]->(sec010),

// ============================================================================
// BUGS
// ============================================================================

(bug201)-[:REFERENCES {similarity_score:0.0}]->(sec001),
(bug201)-[:REFERENCES {similarity_score:0.0}]->(sec020),

(bug202)-[:REFERENCES {similarity_score:0.0}]->(sec020),

(bug203)-[:REFERENCES {similarity_score:0.0}]->(sec021),

(bug301)-[:REFERENCES {similarity_score:0.0}]->(sec024),
(bug301)-[:REFERENCES {similarity_score:0.0}]->(sec005),

(bug302)-[:REFERENCES {similarity_score:0.0}]->(sec025),
(bug302)-[:REFERENCES {similarity_score:0.0}]->(sec033),

(bug303)-[:REFERENCES {similarity_score:0.0}]->(sec026),

(bug401)-[:REFERENCES {similarity_score:0.0}]->(sec034),

(bug402)-[:REFERENCES {similarity_score:0.0}]->(sec035),
(bug402)-[:REFERENCES {similarity_score:0.0}]->(sec010)

RETURN 'REFERENCES relationships created';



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

//
// Folders to Files


MATCH

(folder003:Folder {folder_id:'folder-003'}),
(folder004:Folder {folder_id:'folder-004'}),
(folder005:Folder {folder_id:'folder-005'}),
(folder006:Folder {folder_id:'folder-006'}),
(folder007:Folder {folder_id:'folder-007'}),
(folder008:Folder {folder_id:'folder-008'}),

(file001:File {file_id:'file-001'}),
(file002:File {file_id:'file-002'}),
(file003:File {file_id:'file-003'}),
(file004:File {file_id:'file-004'}),

(file005:File {file_id:'file-005'}),
(file006:File {file_id:'file-006'}),
(file007:File {file_id:'file-007'}),
(file008:File {file_id:'file-008'}),
(file009:File {file_id:'file-009'}),

(file010:File {file_id:'file-010'}),
(file011:File {file_id:'file-011'}),
(file012:File {file_id:'file-012'}),

(file013:File {file_id:'file-013'}),
(file014:File {file_id:'file-014'}),

(file015:File {file_id:'file-015'}),
(file016:File {file_id:'file-016'}),
(file017:File {file_id:'file-017'}),
(file018:File {file_id:'file-018'}),
(file019:File {file_id:'file-019'}),

(file020:File {file_id:'file-020'})

CREATE

// Controllers
(folder003)-[:CONTAINS]->(file001),
(folder003)-[:CONTAINS]->(file002),
(folder003)-[:CONTAINS]->(file003),
(folder003)-[:CONTAINS]->(file004),

// Services
(folder004)-[:CONTAINS]->(file005),
(folder004)-[:CONTAINS]->(file006),
(folder004)-[:CONTAINS]->(file007),
(folder004)-[:CONTAINS]->(file008),
(folder004)-[:CONTAINS]->(file009),

// Security
(folder005)-[:CONTAINS]->(file010),
(folder005)-[:CONTAINS]->(file011),
(folder005)-[:CONTAINS]->(file012),

// Integrations
(folder006)-[:CONTAINS]->(file013),
(folder006)-[:CONTAINS]->(file014),

// Persistence
(folder007)-[:CONTAINS]->(file015),
(folder007)-[:CONTAINS]->(file016),
(folder007)-[:CONTAINS]->(file017),
(folder007)-[:CONTAINS]->(file018),
(folder007)-[:CONTAINS]->(file019),

// Notifications
(folder008)-[:CONTAINS]->(file020)

RETURN count(*);



MATCH

(file001:File {file_id:'file-001'}),
(file002:File {file_id:'file-002'}),
(file003:File {file_id:'file-003'}),
(file004:File {file_id:'file-004'}),
(file005:File {file_id:'file-005'}),
(file006:File {file_id:'file-006'}),
(file007:File {file_id:'file-007'}),
(file008:File {file_id:'file-008'}),
(file009:File {file_id:'file-009'}),
(file010:File {file_id:'file-010'}),
(file011:File {file_id:'file-011'}),
(file012:File {file_id:'file-012'}),
(file013:File {file_id:'file-013'}),
(file014:File {file_id:'file-014'}),
(file015:File {file_id:'file-015'}),
(file016:File {file_id:'file-016'}),
(file017:File {file_id:'file-017'}),
(file018:File {file_id:'file-018'}),
(file019:File {file_id:'file-019'}),
(file020:File {file_id:'file-020'}),

(class001:Class {class_id:'class-001'}),
(class002:Class {class_id:'class-002'}),
(class003:Class {class_id:'class-003'}),
(class004:Class {class_id:'class-004'}),
(class005:Class {class_id:'class-005'}),
(class006:Class {class_id:'class-006'}),
(class007:Class {class_id:'class-007'}),
(class008:Class {class_id:'class-008'}),
(class009:Class {class_id:'class-009'}),
(class010:Class {class_id:'class-010'}),
(class011:Class {class_id:'class-011'}),
(class012:Class {class_id:'class-012'}),
(class013:Class {class_id:'class-013'}),
(class014:Class {class_id:'class-014'}),
(class015:Class {class_id:'class-015'}),
(class016:Class {class_id:'class-016'}),
(class017:Class {class_id:'class-017'}),
(class018:Class {class_id:'class-018'}),
(class019:Class {class_id:'class-019'}),
(class020:Class {class_id:'class-020'})

CREATE

(file001)-[:CONTAINS]->(class001),
(file002)-[:CONTAINS]->(class002),
(file003)-[:CONTAINS]->(class003),
(file004)-[:CONTAINS]->(class004),

(file005)-[:CONTAINS]->(class005),
(file006)-[:CONTAINS]->(class006),
(file007)-[:CONTAINS]->(class007),
(file008)-[:CONTAINS]->(class008),
(file009)-[:CONTAINS]->(class009),

(file010)-[:CONTAINS]->(class010),
(file011)-[:CONTAINS]->(class011),
(file012)-[:CONTAINS]->(class012),

(file013)-[:CONTAINS]->(class013),
(file014)-[:CONTAINS]->(class014),

(file015)-[:CONTAINS]->(class015),
(file016)-[:CONTAINS]->(class016),
(file017)-[:CONTAINS]->(class017),
(file018)-[:CONTAINS]->(class018),
(file019)-[:CONTAINS]->(class019),

(file020)-[:CONTAINS]->(class020)

RETURN count(*);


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


MATCH

(class001:Class {class_id:'class-001'}),
(class002:Class {class_id:'class-002'}),
(class003:Class {class_id:'class-003'}),
(class004:Class {class_id:'class-004'}),
(class005:Class {class_id:'class-005'}),
(class006:Class {class_id:'class-006'}),
(class007:Class {class_id:'class-007'}),
(class009:Class {class_id:'class-009'}),
(class010:Class {class_id:'class-010'}),
(class011:Class {class_id:'class-011'}),
(class012:Class {class_id:'class-012'}),
(class013:Class {class_id:'class-013'}),
(class014:Class {class_id:'class-014'}),
(class015:Class {class_id:'class-015'}),
(class016:Class {class_id:'class-016'}),
(class019:Class {class_id:'class-019'}),
(class020:Class {class_id:'class-020'}),

(method001:Method {method_id:'method-001'}),
(method002:Method {method_id:'method-002'}),
(method003:Method {method_id:'method-003'}),
(method004:Method {method_id:'method-004'}),
(method005:Method {method_id:'method-005'}),
(method006:Method {method_id:'method-006'}),
(method007:Method {method_id:'method-007'}),
(method008:Method {method_id:'method-008'}),
(method009:Method {method_id:'method-009'}),
(method010:Method {method_id:'method-010'}),
(method011:Method {method_id:'method-011'}),
(method012:Method {method_id:'method-012'}),
(method013:Method {method_id:'method-013'}),
(method014:Method {method_id:'method-014'}),
(method015:Method {method_id:'method-015'}),
(method016:Method {method_id:'method-016'}),
(method017:Method {method_id:'method-017'}),
(method018:Method {method_id:'method-018'}),
(method019:Method {method_id:'method-019'}),
(method020:Method {method_id:'method-020'}),
(method021:Method {method_id:'method-021'}),
(method022:Method {method_id:'method-022'}),
(method023:Method {method_id:'method-023'}),
(method024:Method {method_id:'method-024'}),
(method025:Method {method_id:'method-025'}),
(method026:Method {method_id:'method-026'}),
(method027:Method {method_id:'method-027'}),
(method028:Method {method_id:'method-028'}),
(method029:Method {method_id:'method-029'}),
(method030:Method {method_id:'method-030'}),
(method031:Method {method_id:'method-031'}),
(method032:Method {method_id:'method-032'}),
(method033:Method {method_id:'method-033'}),
(method034:Method {method_id:'method-034'}),
(method035:Method {method_id:'method-035'}),
(method036:Method {method_id:'method-036'}),
(method037:Method {method_id:'method-037'}),
(method038:Method {method_id:'method-038'}),
(method039:Method {method_id:'method-039'}),
(method040:Method {method_id:'method-040'}),
(method041:Method {method_id:'method-041'})

CREATE

(class001)-[:CONTAINS]->(method001),
(class001)-[:CONTAINS]->(method002),
(class001)-[:CONTAINS]->(method003),

(class002)-[:CONTAINS]->(method004),
(class002)-[:CONTAINS]->(method005),
(class002)-[:CONTAINS]->(method006),
(class002)-[:CONTAINS]->(method007),

(class003)-[:CONTAINS]->(method008),
(class003)-[:CONTAINS]->(method009),
(class003)-[:CONTAINS]->(method010),

(class004)-[:CONTAINS]->(method011),
(class004)-[:CONTAINS]->(method012),

(class005)-[:CONTAINS]->(method013),
(class005)-[:CONTAINS]->(method014),
(class005)-[:CONTAINS]->(method015),
(class005)-[:CONTAINS]->(method016),

(class006)-[:CONTAINS]->(method017),
(class006)-[:CONTAINS]->(method018),
(class006)-[:CONTAINS]->(method019),

(class007)-[:CONTAINS]->(method020),
(class007)-[:CONTAINS]->(method021),
(class007)-[:CONTAINS]->(method022),
(class007)-[:CONTAINS]->(method023),

(class010)-[:CONTAINS]->(method024),
(class010)-[:CONTAINS]->(method025),
(class010)-[:CONTAINS]->(method026),

(class011)-[:CONTAINS]->(method027),
(class011)-[:CONTAINS]->(method028),

(class012)-[:CONTAINS]->(method029),
(class012)-[:CONTAINS]->(method030),

(class009)-[:CONTAINS]->(method031),
(class009)-[:CONTAINS]->(method032),

(class020)-[:CONTAINS]->(method033),
(class020)-[:CONTAINS]->(method034),

(class015)-[:CONTAINS]->(method035),
(class015)-[:CONTAINS]->(method036),

(class016)-[:CONTAINS]->(method037),
(class016)-[:CONTAINS]->(method038),

(class019)-[:CONTAINS]->(method039),

(class013)-[:CONTAINS]->(method040),

(class014)-[:CONTAINS]->(method041)

RETURN count(*);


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



// ============================================================================
// Identifying Flows automatically
// ============================================================================

MATCH (start:Method)
WHERE NOT ()-[:CALLS]->(start)

MATCH p=(start)-[:CALLS*]->(end:Method)
WHERE NOT (end)-[:CALLS]->()

WITH nodes(p) AS methods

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

MATCH

(m013:Method {method_id:'method-013'}),
(m015:Method {method_id:'method-015'}),
(m017:Method {method_id:'method-017'}),
(m020:Method {method_id:'method-020'}),
(m021:Method {method_id:'method-021'}),
(m022:Method {method_id:'method-022'}),
(m023:Method {method_id:'method-023'}),

(m024:Method {method_id:'method-024'}),
(m027:Method {method_id:'method-027'}),

(m031:Method {method_id:'method-031'}),

(m033:Method {method_id:'method-033'}),
(m034:Method {method_id:'method-034'}),

(t001:DbTable {table_id:'table-001'}),
(t002:DbTable {table_id:'table-002'}),
(t003:DbTable {table_id:'table-003'}),
(t004:DbTable {table_id:'table-004'}),
(t005:DbTable {table_id:'table-005'}),
(t006:DbTable {table_id:'table-006'}),
(t007:DbTable {table_id:'table-007'}),
(t008:DbTable {table_id:'table-008'})

CREATE

(m013)-[:ACCESSES]->(t001),
(m015)-[:ACCESSES]->(t001),

(m017)-[:ACCESSES]->(t002),

(m020)-[:ACCESSES]->(t003),
(m021)-[:ACCESSES]->(t003),
(m022)-[:ACCESSES]->(t003),
(m023)-[:ACCESSES]->(t003),

(m024)-[:ACCESSES]->(t004),
(m024)-[:ACCESSES]->(t006),

(m027)-[:ACCESSES]->(t005),
(m027)-[:ACCESSES]->(t006),

(m031)-[:ACCESSES]->(t007),

(m033)-[:ACCESSES]->(t008),
(m034)-[:ACCESSES]->(t008);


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

MATCH
(f:File {file_id:'file-021'}),
(t:UnitTest)

MERGE (f)-[:CONTAINS]->(t);

MATCH

(test001:UnitTest {test_id:'test-001'}),
(test002:UnitTest {test_id:'test-002'}),
(test003:UnitTest {test_id:'test-003'}),
(test004:UnitTest {test_id:'test-004'}),
(test005:UnitTest {test_id:'test-005'}),
(test006:UnitTest {test_id:'test-006'}),
(test007:UnitTest {test_id:'test-007'}),
(test008:UnitTest {test_id:'test-008'}),
(test009:UnitTest {test_id:'test-009'}),
(test010:UnitTest {test_id:'test-010'}),
(test011:UnitTest {test_id:'test-011'}),
(test012:UnitTest {test_id:'test-012'}),
(test013:UnitTest {test_id:'test-013'}),

(method013:Method {method_id:'method-013'}),
(method015:Method {method_id:'method-015'}),
(method017:Method {method_id:'method-017'}),
(method020:Method {method_id:'method-020'}),
(method021:Method {method_id:'method-021'}),
(method022:Method {method_id:'method-022'}),
(method023:Method {method_id:'method-023'}),
(method024:Method {method_id:'method-024'}),
(method027:Method {method_id:'method-027'}),
(method029:Method {method_id:'method-029'}),
(method030:Method {method_id:'method-030'}),
(method011:Method {method_id:'method-011'}),
(method040:Method {method_id:'method-040'})

CREATE

(test001)-[:TESTS]->(method013),
(test002)-[:TESTS]->(method015),
(test003)-[:TESTS]->(method017),
(test004)-[:TESTS]->(method020),
(test005)-[:TESTS]->(method021),
(test006)-[:TESTS]->(method022),
(test007)-[:TESTS]->(method023),
(test008)-[:TESTS]->(method024),
(test009)-[:TESTS]->(method027),
(test010)-[:TESTS]->(method029),
(test011)-[:TESTS]->(method030),
(test012)-[:TESTS]->(method011),
(test013)-[:TESTS]->(method040);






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
// FEATURE IMPLEMENTATION PRs
// ============================================================================

MATCH

(wi101:WorkItem {work_item_id:'WI-101'}),
(wi102:WorkItem {work_item_id:'WI-102'}),
(wi103:WorkItem {work_item_id:'WI-103'}),
(wi104:WorkItem {work_item_id:'WI-104'}),
(wi105:WorkItem {work_item_id:'WI-105'}),

(wi106:WorkItem {work_item_id:'WI-106'}),
(wi107:WorkItem {work_item_id:'WI-107'}),
(wi108:WorkItem {work_item_id:'WI-108'}),
(wi109:WorkItem {work_item_id:'WI-109'}),

(wi110:WorkItem {work_item_id:'WI-110'}),
(wi111:WorkItem {work_item_id:'WI-111'}),
(wi112:WorkItem {work_item_id:'WI-112'}),
(wi113:WorkItem {work_item_id:'WI-113'}),

(bug201:Bug {bug_id:'BUG-201'}),
(bug202:Bug {bug_id:'BUG-202'}),
(bug203:Bug {bug_id:'BUG-203'}),

(bug301:Bug {bug_id:'BUG-301'}),
(bug302:Bug {bug_id:'BUG-302'}),
(bug303:Bug {bug_id:'BUG-303'}),

(bug401:Bug {bug_id:'BUG-401'}),
(bug402:Bug {bug_id:'BUG-402'}),

(pr101:PullRequest {pr_id:'PR-101'}),
(pr102:PullRequest {pr_id:'PR-102'}),
(pr103:PullRequest {pr_id:'PR-103'}),
(pr104:PullRequest {pr_id:'PR-104'}),
(pr105:PullRequest {pr_id:'PR-105'}),

(pr106:PullRequest {pr_id:'PR-106'}),
(pr107:PullRequest {pr_id:'PR-107'}),
(pr108:PullRequest {pr_id:'PR-108'}),
(pr109:PullRequest {pr_id:'PR-109'}),

(pr110:PullRequest {pr_id:'PR-110'}),
(pr111:PullRequest {pr_id:'PR-111'}),
(pr112:PullRequest {pr_id:'PR-112'}),
(pr113:PullRequest {pr_id:'PR-113'}),

(pr201:PullRequest {pr_id:'PR-201'}),
(pr202:PullRequest {pr_id:'PR-202'}),
(pr203:PullRequest {pr_id:'PR-203'}),

(pr301:PullRequest {pr_id:'PR-301'}),
(pr302:PullRequest {pr_id:'PR-302'}),
(pr303:PullRequest {pr_id:'PR-303'}),

(pr401:PullRequest {pr_id:'PR-401'}),
(pr402:PullRequest {pr_id:'PR-402'})

CREATE

(wi101)-[:ASSOCIATED_WITH]->(pr101),
(wi102)-[:ASSOCIATED_WITH]->(pr102),
(wi103)-[:ASSOCIATED_WITH]->(pr103),
(wi104)-[:ASSOCIATED_WITH]->(pr104),
(wi105)-[:ASSOCIATED_WITH]->(pr105),

(wi106)-[:ASSOCIATED_WITH]->(pr106),
(wi107)-[:ASSOCIATED_WITH]->(pr107),
(wi108)-[:ASSOCIATED_WITH]->(pr108),
(wi109)-[:ASSOCIATED_WITH]->(pr109),

(wi110)-[:ASSOCIATED_WITH]->(pr110),
(wi111)-[:ASSOCIATED_WITH]->(pr111),
(wi112)-[:ASSOCIATED_WITH]->(pr112),
(wi113)-[:ASSOCIATED_WITH]->(pr113),

// ============================================================================
// BUG FIX PRs
// ============================================================================

(bug201)-[:ASSOCIATED_WITH]->(pr201),
(bug202)-[:ASSOCIATED_WITH]->(pr202),
(bug203)-[:ASSOCIATED_WITH]->(pr203),

(bug301)-[:ASSOCIATED_WITH]->(pr301),
(bug302)-[:ASSOCIATED_WITH]->(pr302),
(bug303)-[:ASSOCIATED_WITH]->(pr303),

(bug401)-[:ASSOCIATED_WITH]->(pr401),
(bug402)-[:ASSOCIATED_WITH]->(pr402)

RETURN count(*);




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


MATCH

(pr101:PullRequest {pr_id:'PR-101'}),
(pr102:PullRequest {pr_id:'PR-102'}),
(pr103:PullRequest {pr_id:'PR-103'}),
(pr104:PullRequest {pr_id:'PR-104'}),
(pr105:PullRequest {pr_id:'PR-105'}),

(pr106:PullRequest {pr_id:'PR-106'}),
(pr107:PullRequest {pr_id:'PR-107'}),
(pr108:PullRequest {pr_id:'PR-108'}),
(pr109:PullRequest {pr_id:'PR-109'}),

(pr110:PullRequest {pr_id:'PR-110'}),
(pr111:PullRequest {pr_id:'PR-111'}),
(pr112:PullRequest {pr_id:'PR-112'}),
(pr113:PullRequest {pr_id:'PR-113'}),

(pr201:PullRequest {pr_id:'PR-201'}),
(pr202:PullRequest {pr_id:'PR-202'}),
(pr203:PullRequest {pr_id:'PR-203'}),

(pr301:PullRequest {pr_id:'PR-301'}),
(pr302:PullRequest {pr_id:'PR-302'}),
(pr303:PullRequest {pr_id:'PR-303'}),

(pr401:PullRequest {pr_id:'PR-401'}),
(pr402:PullRequest {pr_id:'PR-402'}),

(commit101:Commit {commit_id:'commit-101'}),
(commit102:Commit {commit_id:'commit-102'}),
(commit103:Commit {commit_id:'commit-103'}),
(commit104:Commit {commit_id:'commit-104'}),
(commit105:Commit {commit_id:'commit-105'}),

(commit106:Commit {commit_id:'commit-106'}),
(commit107:Commit {commit_id:'commit-107'}),
(commit108:Commit {commit_id:'commit-108'}),
(commit109:Commit {commit_id:'commit-109'}),

(commit110:Commit {commit_id:'commit-110'}),
(commit111:Commit {commit_id:'commit-111'}),
(commit112:Commit {commit_id:'commit-112'}),
(commit113:Commit {commit_id:'commit-113'}),

(commit201:Commit {commit_id:'commit-201'}),
(commit202:Commit {commit_id:'commit-202'}),
(commit203:Commit {commit_id:'commit-203'}),

(commit301:Commit {commit_id:'commit-301'}),
(commit302:Commit {commit_id:'commit-302'}),
(commit303:Commit {commit_id:'commit-303'}),

(commit401:Commit {commit_id:'commit-401'}),
(commit402:Commit {commit_id:'commit-402'})

CREATE

(pr101)-[:CONTAINS]->(commit101),
(pr102)-[:CONTAINS]->(commit102),
(pr103)-[:CONTAINS]->(commit103),
(pr104)-[:CONTAINS]->(commit104),
(pr105)-[:CONTAINS]->(commit105),

(pr106)-[:CONTAINS]->(commit106),
(pr107)-[:CONTAINS]->(commit107),
(pr108)-[:CONTAINS]->(commit108),
(pr109)-[:CONTAINS]->(commit109),

(pr110)-[:CONTAINS]->(commit110),
(pr111)-[:CONTAINS]->(commit111),
(pr112)-[:CONTAINS]->(commit112),
(pr113)-[:CONTAINS]->(commit113),

(pr201)-[:CONTAINS]->(commit201),
(pr202)-[:CONTAINS]->(commit202),
(pr203)-[:CONTAINS]->(commit203),

(pr301)-[:CONTAINS]->(commit301),
(pr302)-[:CONTAINS]->(commit302),
(pr303)-[:CONTAINS]->(commit303),

(pr401)-[:CONTAINS]->(commit401),
(pr402)-[:CONTAINS]->(commit402)

RETURN count(*);




// ============================================================================
// Commit to File mapping
// ============================================================================

MATCH

(commit101:Commit {commit_id:'commit-101'}),
(commit102:Commit {commit_id:'commit-102'}),
(commit103:Commit {commit_id:'commit-103'}),
(commit104:Commit {commit_id:'commit-104'}),
(commit105:Commit {commit_id:'commit-105'}),

(commit106:Commit {commit_id:'commit-106'}),
(commit107:Commit {commit_id:'commit-107'}),
(commit108:Commit {commit_id:'commit-108'}),
(commit109:Commit {commit_id:'commit-109'}),

(commit110:Commit {commit_id:'commit-110'}),
(commit111:Commit {commit_id:'commit-111'}),
(commit112:Commit {commit_id:'commit-112'}),
(commit113:Commit {commit_id:'commit-113'}),

(commit201:Commit {commit_id:'commit-201'}),
(commit202:Commit {commit_id:'commit-202'}),
(commit203:Commit {commit_id:'commit-203'}),

(commit301:Commit {commit_id:'commit-301'}),
(commit302:Commit {commit_id:'commit-302'}),
(commit303:Commit {commit_id:'commit-303'}),

(commit401:Commit {commit_id:'commit-401'}),
(commit402:Commit {commit_id:'commit-402'}),

(file001:File {file_id:'file-001'}),
(file002:File {file_id:'file-002'}),
(file003:File {file_id:'file-003'}),
(file004:File {file_id:'file-004'}),

(file005:File {file_id:'file-005'}),
(file006:File {file_id:'file-006'}),
(file007:File {file_id:'file-007'}),
(file008:File {file_id:'file-008'}),
(file009:File {file_id:'file-009'}),

(file010:File {file_id:'file-010'}),
(file011:File {file_id:'file-011'}),
(file012:File {file_id:'file-012'}),

(file013:File {file_id:'file-013'}),
(file014:File {file_id:'file-014'}),

(file015:File {file_id:'file-015'}),
(file016:File {file_id:'file-016'}),
(file017:File {file_id:'file-017'}),
(file018:File {file_id:'file-018'}),
(file019:File {file_id:'file-019'}),

(file020:File {file_id:'file-020'})

CREATE

// WI-101 Register Sample
(commit101)-[:MODIFIES]->(file001),
(commit101)-[:MODIFIES]->(file005),
(commit101)-[:MODIFIES]->(file015),

// WI-102 Validate Metadata
(commit102)-[:MODIFIES]->(file005),

// WI-103 Assign Laboratory
(commit103)-[:MODIFIES]->(file001),
(commit103)-[:MODIFIES]->(file005),

// WI-104 Registration Exceptions
(commit104)-[:MODIFIES]->(file005),
(commit104)-[:MODIFIES]->(file009),
(commit104)-[:MODIFIES]->(file019),

// WI-105 Test Orders
(commit105)-[:MODIFIES]->(file006),
(commit105)-[:MODIFIES]->(file017),

// WI-106 Enter Results
(commit106)-[:MODIFIES]->(file002),
(commit106)-[:MODIFIES]->(file007),
(commit106)-[:MODIFIES]->(file016),

// WI-107 Validate Results
(commit107)-[:MODIFIES]->(file002),
(commit107)-[:MODIFIES]->(file007),

// WI-108 Approve Results
(commit108)-[:MODIFIES]->(file002),
(commit108)-[:MODIFIES]->(file007),
(commit108)-[:MODIFIES]->(file011),

// WI-109 Release Results
(commit109)-[:MODIFIES]->(file002),
(commit109)-[:MODIFIES]->(file007),
(commit109)-[:MODIFIES]->(file004),
(commit109)-[:MODIFIES]->(file008),
(commit109)-[:MODIFIES]->(file013),
(commit109)-[:MODIFIES]->(file020),

// WI-110 Authentication
(commit110)-[:MODIFIES]->(file003),
(commit110)-[:MODIFIES]->(file010),
(commit110)-[:MODIFIES]->(file018),

// WI-111 RBAC
(commit111)-[:MODIFIES]->(file011),
(commit111)-[:MODIFIES]->(file018),

// WI-112 MFA
(commit112)-[:MODIFIES]->(file003),
(commit112)-[:MODIFIES]->(file012),

// WI-113 Audit Logging
(commit113)-[:MODIFIES]->(file009),
(commit113)-[:MODIFIES]->(file019),

// BUG-201
(commit201)-[:MODIFIES]->(file005),
(commit201)-[:MODIFIES]->(file015),

// BUG-202
(commit202)-[:MODIFIES]->(file005),

// BUG-203
(commit203)-[:MODIFIES]->(file005),

// BUG-301
(commit301)-[:MODIFIES]->(file007),

// BUG-302
(commit302)-[:MODIFIES]->(file007),
(commit302)-[:MODIFIES]->(file011),

// BUG-303
(commit303)-[:MODIFIES]->(file020),
(commit303)-[:MODIFIES]->(file013),

// BUG-401
(commit401)-[:MODIFIES]->(file003),
(commit401)-[:MODIFIES]->(file010),
(commit401)-[:MODIFIES]->(file012),

// BUG-402
(commit402)-[:MODIFIES]->(file009),
(commit402)-[:MODIFIES]->(file019)

RETURN count(*);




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