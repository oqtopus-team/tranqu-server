import json

import grpc  # type: ignore[import-untyped]

from tranqu_server.proto.v1 import tranqu_pb2, tranqu_pb2_grpc

program = """OPENQASM 3.0;
include "stdgates.inc";
qubit[2] q;
bit[2] c;

h q[0];
cx q[0], q[1];
c = measure q;
"""

options = {"basis_gates": ["id", "sx", "x", "rz", "cx"]}

with grpc.insecure_channel("localhost:50051") as channel:
    stub = tranqu_pb2_grpc.TranspilerServiceStub(channel)

    request = tranqu_pb2.TranspileRequest(  # type: ignore[attr-defined]
        request_id="id",
        program=program,
        program_lib="openqasm3",
        transpiler_lib="qiskit",
        transpiler_options=json.dumps(options),
        # device="example_device",  # ruff: ignore[commented-out-code]
        # device_lib=json.dumps({"optimization_level": 2}),  # ruff: ignore[commented-out-code]
    )
    response = stub.Transpile(request)

    # show response
    print("Response from server:")  # ruff: ignore[print]
    print(f"  {response.status=}")  # ruff: ignore[print]
    print(f"  {response.transpiled_program=}")  # ruff: ignore[print]
    print(f"  {response.stats=}")  # ruff: ignore[print]
    print(f"  {response.virtual_physical_mapping=}")  # ruff: ignore[print]
