# openmetadata-service/src/main/java/org/openmetadata/service/lock

엔티티 삭제 시 하위 엔티티가 고아로 남지 않도록 계층 잠금을 관리하는 HierarchicalLockManager. acquireDeletionLock 으로 잠그고 checkModificationAllowed 로 수정 가능 여부를 확인한다.

## HierarchicalLockManager.java
- 이 파일을 씀 (2): service:initialization/ LockManagerInitializer.java; service:jdbi3/ EntityRepository.java
- 이 파일이 씀 (5): service:/ Entity.java; service:exception/ EntityLockedException.java; service:jdbi3/ DeletionLock.java, DeletionLockDAO.java; openmetadata-spec/src/main/java/org/openmetadata/schema/ EntityInterface.java
