# DataPersistence PoC - S-Semi 시료 생산주문관리 시스템

## 목적

S-Semi 시료 생산주문관리 시스템(SampleOrderSystem) 본 구현에 앞서, JSON 파일 기반의 데이터
영속성과 CRUD(Create/Read/Update/Delete)가 정상 동작하는지 검증하는 PoC(Proof of Concept)이다.

핵심 검증 목표:

- Sample, Order 두 도메인 모델에 대해 JSON 파일을 저장소로 사용하는 Repository 계층 구현
- Model은 저장 방식(JSON)을 알지 못하도록 계층 분리
- 애플리케이션을 재실행해도 이전에 저장한 데이터가 그대로 유지되는지 확인

## 구조

```
main.py                      # CRUD 데모 실행 스크립트
models/
  sample.py                  # Sample dataclass (to_dict/from_dict)
  order.py                   # Order dataclass (to_dict/from_dict)
repository/
  json_repository.py         # JSON 파일 read/write 공통 유틸
  sample_repository.py       # Sample CRUD (data/samples.json)
  order_repository.py        # Order CRUD (data/orders.json)
data/
  samples.json                # 시료 데이터 저장 파일
  orders.json                  # 주문 데이터 저장 파일
```

## 실행 방법

```
python main.py
```

실행하면 Sample과 Order 각각에 대해 조회 -> 생성 -> 조회 -> 수정 -> 전체조회 -> 삭제 순서로
CRUD 전체 과정을 콘솔에 출력하며 데모를 진행한다.

## 영속성 확인 방법

1. `python main.py`를 처음 실행하면 `data/samples.json`에 미리 등록된 시료(S-001)를 조회한
   뒤 새 시료(S-002)를 생성/수정/삭제하는 과정을 보여준다.
2. 실행이 끝나면 `data/samples.json`, `data/orders.json` 파일을 직접 열어 데모 중 남긴
   최종 상태(S-002는 삭제되어 사라지고 S-001만 남음)가 파일에 그대로 반영되어 있는지 확인한다.
3. 프로세스를 종료한 뒤 `python main.py`를 다시 실행해도, 최초 실행 이전에 존재하던
   S-001 데이터가 계속 조회되는 것으로 파일 기반 영속성이 유지됨을 확인할 수 있다.
4. Order는 주문번호가 분 단위(`ORD-YYYYMMDD-HHMM`)로 생성되므로, 같은 분 안에 두 번
   실행하면 중복 주문번호 오류(ValueError)가 발생하는 것도 확인할 수 있다(정상 동작).
